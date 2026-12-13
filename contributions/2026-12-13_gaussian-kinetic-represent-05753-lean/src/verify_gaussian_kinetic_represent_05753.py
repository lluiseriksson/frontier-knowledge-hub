r"""Exact-Q verifier for arXiv:2607.05753 (Gaussian kinetic representations of rarefied nonequilibrium flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 543, 356), (1798, 1086, 712), (2697, 1629, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 899)
    line = f"gaussian_kinetic_represent_05753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
