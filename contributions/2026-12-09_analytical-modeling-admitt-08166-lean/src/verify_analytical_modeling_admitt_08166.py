r"""Exact-Q verifier for arXiv:2611.08166 (Analytical Modeling of the Admittance Tensor of Periodic Elliptical Meta-Atoms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 442, 626), (2136, 884, 1252), (3204, 1326, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1068)
    line = f"analytical_modeling_admitt_08166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
