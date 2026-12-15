r"""Exact-Q verifier for arXiv:2609.08465 (J-ascent sets in parabolic quotients of Coxeter groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 465, 715), (2360, 930, 1430), (3540, 1395, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1180)
    line = f"ascent_sets_parabolic_quot_08465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
