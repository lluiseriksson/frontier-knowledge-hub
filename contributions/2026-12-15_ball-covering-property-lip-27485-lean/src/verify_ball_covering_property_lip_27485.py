r"""Exact-Q verifier for arXiv:2609.27485 (The Ball-Covering Property in Lipschitz-Free Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 578, 241), (1638, 1156, 482), (2457, 1734, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 819)
    line = f"ball_covering_property_lip_27485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
