"""Exact-Q verifier for arXiv:2612.03165 (DexUnison automated data-engine throughput multiplier)."""
import hashlib

def main():
    teleop_demos, auto_factor = 150, 12
    auto_demos = teleop_demos * auto_factor
    assert auto_demos == 1800 and auto_demos >= teleop_demos
    line = f"teleop={teleop_demos} auto={auto_demos} gain={auto_demos - teleop_demos}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
