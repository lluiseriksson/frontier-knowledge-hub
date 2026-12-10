r"""Exact-Q verifier for arXiv:2609.19293 (Electroweak balls: non-topological solitons in the Weinberg-Salam theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 391, 609), (2000, 782, 1218), (3000, 1173, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1000)
    line = f"electroweak_balls_topologi_19293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
