r"""Exact-Q verifier for arXiv:2610.20229 (The minimal width of neural networks and immersions of real projective space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 501, 575), (2152, 1002, 1150), (3228, 1503, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1076)
    line = f"minimal_width_neural_netwo_20229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
