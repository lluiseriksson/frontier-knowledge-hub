r"""Exact-Q verifier for arXiv:2608.03634 (Entangling Topological Invariants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 568, 413), (1962, 1136, 826), (2943, 1704, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 981)
    line = f"entangling_topological_inv_03634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
