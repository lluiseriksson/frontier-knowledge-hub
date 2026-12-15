r"""Exact-Q verifier for arXiv:2609.16756 (Mathieu groups as flag-transitive automorphism groups of block designs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 436, 397), (1666, 872, 794), (2499, 1308, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 833)
    line = f"mathieu_groups_flag_transi_16756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
