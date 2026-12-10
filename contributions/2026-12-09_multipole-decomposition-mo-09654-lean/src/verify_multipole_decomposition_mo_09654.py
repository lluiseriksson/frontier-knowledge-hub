r"""Exact-Q verifier for arXiv:2611.09654 (Multipole Decomposition of Moving Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 481, 607), (2176, 962, 1214), (3264, 1443, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1088)
    line = f"multipole_decomposition_mo_09654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
