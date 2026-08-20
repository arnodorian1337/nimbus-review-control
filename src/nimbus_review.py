"""Helpers for small service-level objective dashboards."""


def normalize_service(name: str) -> str:
    """Return a stable lowercase slug for a service display name."""
    return "-".join(name.strip().lower().split())


def burn_rate(errors: int, requests: int, objective: float = 0.999) -> float:
    """Return observed error rate divided by the permitted error rate."""
    if requests <= 0:
        raise ValueError("requests must be positive")
    if not 0 < objective < 1:
        raise ValueError("objective must be between zero and one")
    return (errors / requests) / (1 - objective)
