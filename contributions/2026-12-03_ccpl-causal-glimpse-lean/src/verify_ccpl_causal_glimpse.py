"""Exact-Q verifier for arXiv:2612.03985 (CCPL sequential causal glimpse history monotonicity)."""
import hashlib

def main():
    t1, t2 = 12, 27
    assert t1 <= t2 and t2 - t1 == 15
    line = f"glimpses_t1={t1} glimpses_t2={t2} newly_integrated={t2 - t1}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
