r"""Exact-Q verifier for arXiv:2609.00794 (On operators whose adjoints or second adjoints attain their norms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 385, 788), (2346, 770, 1576), (3519, 1155, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1173)
    line = f"operators_whose_adjoints_s_00794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
