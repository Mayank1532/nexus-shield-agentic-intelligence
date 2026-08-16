"""Evidence acquisition package."""

from nexus_shield.acquisition.interface import EvidenceAcquirer
from nexus_shield.acquisition.local_text import LocalTextAcquirer
from nexus_shield.acquisition.models import (
    AcquisitionResult,
    AcquisitionStatus,
)

__all__ = [
    "AcquisitionResult",
    "AcquisitionStatus",
    "EvidenceAcquirer",
    "LocalTextAcquirer",
]
