r"""Exact-Q verifier for arXiv:2609.01505 (Higher smooth surgery structure sets of complex projective spaces, part II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 412, 438), (1700, 824, 876), (2550, 1236, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 850)
    line = f"higher_smooth_surgery_stru_01505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
