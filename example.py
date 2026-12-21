def ready(probes):
    return len(probes) >= 2 and all(200 <= s < 300 for s in probes[-2:])


if __name__ == "__main__":
    assert not ready([200])
    assert not ready([200,503,200])
    assert ready([503,200,204])
    print("All examples passed")
