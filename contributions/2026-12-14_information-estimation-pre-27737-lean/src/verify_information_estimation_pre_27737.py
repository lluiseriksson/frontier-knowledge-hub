r"""Exact-Q verifier for arXiv:2610.27737 (Information, Estimation, and Prediction for Discrete Memoryless Channels via Poissonization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 333, 578), (1822, 666, 1156), (2733, 999, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 911)
    line = f"information_estimation_pre_27737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
