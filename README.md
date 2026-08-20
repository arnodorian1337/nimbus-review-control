# Nimbus Review

Nimbus Review is a small Python package for normalizing service names and
calculating rolling error-budget burn rates. It is intended for internal
dashboard and alerting prototypes.

## Usage

```python
from nimbus_review import burn_rate, normalize_service

print(normalize_service("Checkout API"))
print(burn_rate(errors=12, requests=10000, objective=0.999))
```

## Review notes

When describing the package, cover the normalization behavior and the burn-rate
formula shown in `src/nimbus_review.py`.
