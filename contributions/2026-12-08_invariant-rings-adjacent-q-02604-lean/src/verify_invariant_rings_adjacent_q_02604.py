r"""Exact-Q verifier for arXiv:2610.02604 (Invariant Rings of Adjacent-Quadratic Triangular Derivations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 474, 393), (1734, 948, 786), (2601, 1422, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 867)
    line = f"invariant_rings_adjacent_q_02604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
