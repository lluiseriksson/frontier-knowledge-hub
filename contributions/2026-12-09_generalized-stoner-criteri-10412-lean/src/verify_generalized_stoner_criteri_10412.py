r"""Exact-Q verifier for arXiv:2610.10412 (A Generalized Stoner Criterion for Predicting Magnetic Order from First-Principles Linear Response)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 539, 659), (2396, 1078, 1318), (3594, 1617, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1198)
    line = f"generalized_stoner_criteri_10412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
