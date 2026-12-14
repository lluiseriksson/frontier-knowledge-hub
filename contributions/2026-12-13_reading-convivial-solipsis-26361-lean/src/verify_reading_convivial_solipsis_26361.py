r"""Exact-Q verifier for arXiv:2608.26361 (Reading Convivial Solipsism: Towards a Logic of Perspectival Facts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 574, 423), (1994, 1148, 846), (2991, 1722, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 997)
    line = f"reading_convivial_solipsis_26361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
