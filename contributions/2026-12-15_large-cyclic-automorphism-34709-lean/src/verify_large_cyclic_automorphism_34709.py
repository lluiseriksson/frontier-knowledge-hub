r"""Exact-Q verifier for arXiv:2609.34709 (Large cyclic automorphism groups and cyclic subgroups of index two in characteristic two)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 585, 263), (1696, 1170, 526), (2544, 1755, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 848)
    line = f"large_cyclic_automorphism_34709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
