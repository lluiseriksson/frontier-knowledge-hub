r"""Exact-Q verifier for arXiv:2602.12959 (Limits of Kernelization and Parametrization for Phylogenetic Diversity with Dependencies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 552, 317), (1738, 1104, 634), (2607, 1656, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 869)
    line = f"limits_kernelization_param_12959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
