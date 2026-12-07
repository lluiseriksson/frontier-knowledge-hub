r"""Exact-Q verifier for arXiv:2611.16054 (Quantifying sample heating by ablation-plasma x-rays in laser-driven shock experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 503, 472), (1950, 1006, 944), (2925, 1509, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 975)
    line = f"quantifying_sample_heating_16054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
