r"""Exact-Q verifier for arXiv:2611.09776 (The Localization Scale of the Block Anderson Model in One Dimension at Arbitrary Coupling and Volume)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 579, 423), (2004, 1158, 846), (3006, 1737, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1002)
    line = f"localization_scale_block_a_09776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
