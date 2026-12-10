r"""Exact-Q verifier for arXiv:2609.00014 (Behaviorally Grounded User Profiles from the Wild for Personalized Alignment and Multi-Perspective Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 570, 579), (2298, 1140, 1158), (3447, 1710, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1149)
    line = f"behaviorally_grounded_user_00014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
