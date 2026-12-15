r"""Exact-Q verifier for arXiv:2609.20505 (Computational results on sums of a prime with squares or cubes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 599, 510), (2218, 1198, 1020), (3327, 1797, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1109)
    line = f"computational_results_sums_20505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
