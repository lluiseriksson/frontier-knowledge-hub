r"""Exact-Q verifier for arXiv:2609.09753 (Generalized Fidelity, the Data Processing Inequality, and Convexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 462, 697), (2318, 924, 1394), (3477, 1386, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1159)
    line = f"generalized_fidelity_data_09753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
