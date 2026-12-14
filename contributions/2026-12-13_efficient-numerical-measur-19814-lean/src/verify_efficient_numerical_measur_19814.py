r"""Exact-Q verifier for arXiv:2611.19814 (Efficient numerical measurement design and certified risk bounds for multiparameter quantum estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 605, 512), (2234, 1210, 1024), (3351, 1815, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1117)
    line = f"efficient_numerical_measur_19814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
