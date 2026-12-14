"""Assessment evidence contracts for Typlore V6.

An assessment is the observed result of one practice event.  It is kept
separate from the learning event itself so that retrospective evidence,
manual records and imported legacy episodes can share one queryable shape
without changing the immutable event ledger.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, Optional
from uuid import uuid4

from ai_student.student.models import ensure_json_object, normalize_data_origin
from ai_student.trajectory.events import normalize_timestamp


ASSESSMENT_SCHEMA_VERSION = "typlore.assessment/1"
ASSESSMENT_OUTCOMES = (
    "correct",
    "incorrect",
    "partial",
    "retry_correct",
    "unanswered",
    "rest",
    "unknown",
)


@dataclass(frozen=True)
class AssessmentRecord:
    student_id: str
    timestamp: str
    outcome: str
    evidence: Any
    data_origin: str
    knowledge_id: Optional[str] = None
    event_id: Optional[str] = None
    score: Optional[float] = None
    max_score: Optional[float] = None
    model_version: Optional[str] = None
    assessment_id: str = field(default_factory=lambda: uuid4().hex)
    schema_version: str = ASSESSMENT_SCHEMA_VERSION

    def __post_init__(self) -> None:
        for name in ("student_id", "outcome", "assessment_id", "schema_version"):
            if not str(getattr(self, name) or "").strip():
                raise ValueError(name + " must not be empty")
        if self.outcome not in ASSESSMENT_OUTCOMES:
            raise ValueError(
                "outcome must be one of: " + ", ".join(ASSESSMENT_OUTCOMES)
            )
        ensure_json_object(self.evidence, "evidence")
        object.__setattr__(self, "data_origin", normalize_data_origin(self.data_origin))
        object.__setattr__(self, "timestamp", normalize_timestamp(self.timestamp))
        if self.max_score is not None and float(self.max_score) <= 0:
            raise ValueError("max_score must be positive")
        if self.score is not None:
            score = float(self.score)
            if score < 0:
                raise ValueError("score must not be negative")
            if self.max_score is not None and score > float(self.max_score) + 1e-9:
                raise ValueError("score must not exceed max_score")
            object.__setattr__(self, "score", score)
        if self.max_score is not None:
            object.__setattr__(self, "max_score", float(self.max_score))

    def normalized_score(self) -> Optional[float]:
        if self.score is None:
            return {
                "correct": 1.0,
                "retry_correct": 0.5,
                "partial": 0.5,
                "incorrect": 0.0,
            }.get(self.outcome)
        if self.max_score:
            return max(0.0, min(1.0, float(self.score) / float(self.max_score)))
        return max(0.0, min(1.0, float(self.score)))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "assessment_id": self.assessment_id,
            "student_id": self.student_id,
            "knowledge_id": self.knowledge_id,
            "event_id": self.event_id,
            "timestamp": self.timestamp,
            "score": self.score,
            "max_score": self.max_score,
            "outcome": self.outcome,
            "evidence": self.evidence,
            "data_origin": self.data_origin,
            "model_version": self.model_version,
            "schema_version": self.schema_version,
        }
