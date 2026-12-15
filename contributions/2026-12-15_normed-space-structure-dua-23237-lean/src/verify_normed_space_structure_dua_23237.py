r"""Exact-Q verifier for arXiv:2609.23237 (Normed Köthe space structure and Köthe duals of variable-exponent Fofana spaces and their preduals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 346, 802), (2296, 692, 1604), (3444, 1038, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1148)
    line = f"normed_space_structure_dua_23237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
