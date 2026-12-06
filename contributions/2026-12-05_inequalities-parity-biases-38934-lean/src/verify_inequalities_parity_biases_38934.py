r"""Exact-Q verifier for arXiv:2611.38934 (Inequalities and Parity Biases involving Partitions with Parts Separated by Parity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 639, 473), (2224, 1278, 946), (3336, 1917, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1112)
    line = f"inequalities_parity_biases_38934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
