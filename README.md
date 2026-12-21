# Awesome Coolify

Decide when a new replica can take traffic.

## Decision

A single successful probe shortens the wait. Two consecutive successes catch a service that goes down immediately after startup. Keep the existing instance available during the observation window.

## Reading path

1. [Define health checks](https://coolify.io/docs/knowledge-base/health-checks)
2. [Review rolling updates](https://coolify.io/docs/knowledge-base/rolling-updates)
3. [Inspect deployment code](https://github.com/coollabsio/coolify)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def ready(probes):
    return len(probes) >= 2 and all(200 <= s < 300 for s in probes[-2:])

assert not ready([200])
assert not ready([200,503,200])
assert ready([503,200,204])
```

## Limitations

This is a proposed rollout policy. Coolify configuration, ports and host capacity require a separate check. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
