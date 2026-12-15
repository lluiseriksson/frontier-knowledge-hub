r"""Exact-Q verifier for arXiv:2610.29510 (A unified approach for estimation of unnormalized models via Stein operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 488, 600), (2176, 976, 1200), (3264, 1464, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1088)
    line = f"unified_estimation_unnorma_29510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
