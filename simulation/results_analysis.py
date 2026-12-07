"""Results Analysis & Pump Recommendation (S7): Selects optimal pump count from scenarios."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Sequence

from simulation.metrics import ScenarioSummary


@dataclass(frozen=True)
class RecommendationResult:
    """Data-driven pump recommendation satisfying the waiting-time SLA."""

    recommended_pumps: int | None
    wait_threshold: float
    feasible_pumps: list[int]
    achieved_wait_time: float | None
    achieved_utilization_pct: float | None
    achieved_avg_queue_length: float | None
    achieved_cars_served: float | None
    target_met: bool
    message_en: str
    message_ar: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def recommend_optimal_pumps(
    scenarios: Sequence[ScenarioSummary],
    wait_threshold: float = 2.0,
) -> RecommendationResult:
    """Select the smallest pump count whose upper 95% CI is within the SLA."""
    if not scenarios:
        raise ValueError("Cannot recommend pumps from an empty scenario list.")

    ordered = sorted(scenarios, key=lambda s: s.num_pumps)
    feasible = [s for s in ordered if s.waiting_time_ci95_upper <= wait_threshold]

    if feasible:
        best = feasible[0]
        return RecommendationResult(
            recommended_pumps=best.num_pumps,
            wait_threshold=wait_threshold,
            feasible_pumps=[s.num_pumps for s in feasible],
            achieved_wait_time=round(best.avg_waiting_time, 4),
            achieved_utilization_pct=round(best.pump_utilization * 100.0, 2),
            achieved_avg_queue_length=round(best.avg_queue_length, 4),
            achieved_cars_served=round(best.cars_served, 2),
            target_met=True,
            message_en=(
                f"Recommended configuration: {best.num_pumps} pump(s). "
                f"Mean waiting time is {best.avg_waiting_time:.2f} min "
                f"(upper 95% CI {best.waiting_time_ci95_upper:.2f} min <= "
                f"{wait_threshold:.2f} min target) with "
                f"{best.pump_utilization * 100:.1f}% pump utilization."
            ),
            message_ar=(
                f"العدد المقترح: {best.num_pumps} طلمبات. "
                f"متوسط الانتظار {best.avg_waiting_time:.2f} دقيقة "
                f"(الحد الأعلى لفترة الثقة 95% = {best.waiting_time_ci95_upper:.2f} دقيقة "
                f"ويحقق شرط ≤ {wait_threshold:.2f}) وبنسبة استغلال "
                f"{best.pump_utilization * 100:.1f}%."
            ),
        )

    closest = min(ordered, key=lambda s: s.avg_waiting_time)
    return RecommendationResult(
        recommended_pumps=None,
        wait_threshold=wait_threshold,
        feasible_pumps=[],
        achieved_wait_time=round(closest.avg_waiting_time, 4),
        achieved_utilization_pct=round(closest.pump_utilization * 100.0, 2),
        achieved_avg_queue_length=round(closest.avg_queue_length, 4),
        achieved_cars_served=round(closest.cars_served, 2),
        target_met=False,
        message_en=(
            f"No pump count from {ordered[0].num_pumps} to {ordered[-1].num_pumps} "
            f"meets the <= {wait_threshold:.2f} min waiting time target. "
            f"Lowest observed wait is {closest.avg_waiting_time:.2f} min at {closest.num_pumps} pumps; "
            f"its upper 95% CI is {closest.waiting_time_ci95_upper:.2f} min."
        ),
        message_ar=(
            f"لا يوجد عدد طلمبات بين {ordered[0].num_pumps} و {ordered[-1].num_pumps} "
            f"يحقق متوسط انتظار ≤ {wait_threshold:.2f} دقيقة. "
            f"أقل متوسط انتظار تحقق هو {closest.avg_waiting_time:.2f} دقيقة عند {closest.num_pumps} طلمبات، "
            f"والحد الأعلى لفترة الثقة 95% هو {closest.waiting_time_ci95_upper:.2f} دقيقة."
        ),
    )


def analyze_scenarios(
    scenarios: Sequence[ScenarioSummary],
    wait_threshold: float = 2.0,
) -> dict[str, Any]:
    """Produce structured analysis and pump recommendation from scenario summaries."""
    recommendation = recommend_optimal_pumps(scenarios, wait_threshold=wait_threshold)
    ordered = sorted(scenarios, key=lambda s: s.num_pumps)
    return {
        "recommendation": recommendation.to_dict(),
        "scenarios": [s.to_dict() for s in ordered],
    }
