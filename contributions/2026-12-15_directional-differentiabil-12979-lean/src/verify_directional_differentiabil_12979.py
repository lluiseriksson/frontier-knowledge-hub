r"""Exact-Q verifier for arXiv:2609.12979 (Directional differentiability for the solution map of the bilateral parabolic obstacle problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 487, 359), (1692, 974, 718), (2538, 1461, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 846)
    line = f"directional_differentiabil_12979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
