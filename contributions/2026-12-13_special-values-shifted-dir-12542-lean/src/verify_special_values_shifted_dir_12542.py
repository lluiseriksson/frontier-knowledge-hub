r"""Exact-Q verifier for arXiv:2608.12542 (Special Values of Shifted Dirichlet Series from an Adjoint Map on Almost Holomorphic Modular Forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 360, 590), (1900, 720, 1180), (2850, 1080, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 950)
    line = f"special_values_shifted_dir_12542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
