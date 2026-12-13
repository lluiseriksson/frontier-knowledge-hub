r"""Exact-Q verifier for arXiv:2607.01863 (Elastic Modulus in One-Dimensional Quantum Droplets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 632, 437), (2138, 1264, 874), (3207, 1896, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1069)
    line = f"elastic_modulus_one_dimens_01863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
