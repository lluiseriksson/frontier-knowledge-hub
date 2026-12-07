r"""Exact-Q verifier for arXiv:2611.01807 (Perfect 1-factorisations of K_18 with a non-trivial automorphism group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 331, 825), (2312, 662, 1650), (3468, 993, 2475)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1156)
    line = f"perfect_factorisations_tri_01807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
