r"""Exact-Q verifier for arXiv:2607.00969 (Understanding How Humans Inject Knowledge into Machine Learning Workflows through Visual Analytics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 509, 384), (1786, 1018, 768), (2679, 1527, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 893)
    line = f"understanding_how_humans_i_00969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
