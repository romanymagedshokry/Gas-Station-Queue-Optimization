$ErrorActionPreference = "Stop"

function Stop-OnFailure($Message) {
    if ($LASTEXITCODE -ne 0) { throw $Message }
}

$expectedRemote = "https://github.com/romanymagedshokry/Gas-Station-Queue-Optimization.git"

Write-Host "`n=== Gas Station Simulator: Safe GitHub Publish ===" -ForegroundColor Cyan

if (-not (Test-Path ".git")) {
    throw "This folder is not a Git repository. Extract the update over your existing cloned repository folder."
}

$gitState = git status --porcelain
if ($LASTEXITCODE -ne 0) { throw "Could not read Git status." }

if ((Test-Path ".git\rebase-merge") -or (Test-Path ".git\rebase-apply") -or (Test-Path ".git\MERGE_HEAD")) {
    throw "A Git merge or rebase is already in progress. Resolve it before publishing."
}

$remote = (git remote get-url origin 2>$null | Select-Object -First 1)
if (-not $remote) {
    git remote add origin $expectedRemote
    Stop-OnFailure "Could not add the origin remote."
} elseif (($remote -replace '\.git$', '').TrimEnd("/") -ne ($expectedRemote -replace '\.git$', '').TrimEnd("/")) {
    throw "The origin remote does not match the expected project repository. No files were pushed."
}

git branch -M main
Stop-OnFailure "Could not switch the current branch name to main."

Write-Host "`n[1/6] Running Python tests..." -ForegroundColor Yellow
python -m pytest -v
Stop-OnFailure "Python tests failed. Nothing was committed or pushed."

if (Get-Command node -ErrorAction SilentlyContinue) {
    Write-Host "`n[2/6] Checking JavaScript syntax..." -ForegroundColor Yellow
    if (Test-Path "app/static/js/script.js") {
        node --check app/static/js/script.js
        Stop-OnFailure "App JavaScript syntax check failed."
    }
    if (Test-Path "public/static/js/script.js") {
        node --check public/static/js/script.js
        Stop-OnFailure "Public JavaScript syntax check failed."
    }
} else {
    Write-Warning "Node.js was not found; JavaScript syntax checks were skipped."
}

Write-Host "`n[3/6] Staging project changes..." -ForegroundColor Yellow
git add -A
Stop-OnFailure "Git staging failed."

git diff --cached --check
Stop-OnFailure "Staged diff contains whitespace errors."

$stagedFiles = @(git diff --cached --name-only)
$blockedFiles = @($stagedFiles | Where-Object {
    ($_ -match '(^|/)\.env($|/)') -or
    ($_ -match '(^|/)\.env\.(?!example$)') -or
    ($_ -match '(?i)(^|/)(id_rsa|id_ed25519|credentials(\.json)?|secrets?\.(json|ya?ml))$') -or
    ($_ -match '(?i)\.(pem|p12|pfx|key)$')
})

if ($blockedFiles.Count -gt 0) {
    Write-Host "Potential secret or private-key files detected (names only):" -ForegroundColor Red
    $blockedFiles | ForEach-Object { Write-Host " - $_" }
    throw "Remove or safely exclude these files before publishing."
}

# Scan staged text files for common credential signatures without printing matched values.
$secretPatterns = @(
    '-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----',
    '\bgh[pousr]_[A-Za-z0-9_]{20,}\b',
    '\bgithub_pat_[A-Za-z0-9_]{20,}\b',
    '\bAKIA[0-9A-Z]{16}\b'
)
foreach ($file in $stagedFiles) {
    if (Test-Path $file -PathType Leaf) {
        try {
            $content = Get-Content -LiteralPath $file -Raw -ErrorAction Stop
            foreach ($pattern in $secretPatterns) {
                if ($content -match $pattern) {
                    throw "A possible credential signature was found in '$file'. The value was not displayed. Remove it and rotate the credential if it is real."
                }
            }
        } catch {
            if ($_.Exception.Message -like "A possible credential signature*") { throw }
        }
    }
}

Write-Host "`n[4/6] Reviewing staged changes..." -ForegroundColor Yellow
git diff --cached --stat
Stop-OnFailure "Could not display staged change summary."

git diff --cached --quiet
$hasStagedChanges = ($LASTEXITCODE -ne 0)
if ($hasStagedChanges) {
    git commit -m "chore: professionalize GitHub repository"
    Stop-OnFailure "Commit failed."
} else {
    Write-Host "No new changes to commit." -ForegroundColor Gray
}

Write-Host "`n[5/6] Synchronizing with origin/main..." -ForegroundColor Yellow
git pull --rebase origin main
Stop-OnFailure "Pull/rebase failed. Resolve any conflict manually; no force push will be attempted."

Write-Host "`n[6/6] Pushing to GitHub..." -ForegroundColor Yellow
git push -u origin main
Stop-OnFailure "Push failed. Check authentication or repository permissions."

Write-Host "`nSUCCESS: Repository checks passed and changes were pushed." -ForegroundColor Green
git log -1 --oneline
git status --short --branch
