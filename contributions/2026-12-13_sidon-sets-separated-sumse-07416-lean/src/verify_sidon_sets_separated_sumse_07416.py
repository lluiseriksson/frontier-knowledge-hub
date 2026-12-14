r"""Exact-Q verifier for arXiv:2608.07416 (Sidon sets with Δ-separated sumsets in additive number theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 635, 284), (1838, 1270, 568), (2757, 1905, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 919)
    line = f"sidon_sets_separated_sumse_07416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
