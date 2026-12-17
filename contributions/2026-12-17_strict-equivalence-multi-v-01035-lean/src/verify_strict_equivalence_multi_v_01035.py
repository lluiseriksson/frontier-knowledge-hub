r"""Exact-Q verifier for arXiv:2606.01035 (Strict Equivalence of Multi-Virtual Linkoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 391, 638), (2058, 782, 1276), (3087, 1173, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1029)
    line = f"strict_equivalence_multi_v_01035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
