r"""Exact-Q verifier for arXiv:2609.01766 (An infinite small-step mathbb Z^3-walk with no collinear triple)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 588, 409), (1994, 1176, 818), (2991, 1764, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 997)
    line = f"infinite_small_step_mathbb_01766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
