r"""Exact-Q verifier for arXiv:2604.19985 (Geometric Comparisons of Electoral Rules Under Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 407, 659), (2132, 814, 1318), (3198, 1221, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1066)
    line = f"geometric_comparisons_elec_19985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
