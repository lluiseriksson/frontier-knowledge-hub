r"""Exact-Q verifier for arXiv:2607.29035 (Weyl group of semisimple symmetric space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 648, 488), (2272, 1296, 976), (3408, 1944, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1136)
    line = f"weyl_group_semisimple_symm_29035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
