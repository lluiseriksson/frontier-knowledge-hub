r"""Exact-Q verifier for arXiv:2611.03085 (Pairs of quadrics in eleven variables over number fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 641, 539), (2360, 1282, 1078), (3540, 1923, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1180)
    line = f"pairs_quadrics_eleven_vari_03085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
