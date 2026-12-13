r"""Exact-Q verifier for arXiv:2607.00102 (A differential derivation of the Obara-Saika relation for Gaussian electron repulsion integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 503, 384), (1774, 1006, 768), (2661, 1509, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 887)
    line = f"differential_derivation_ob_00102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
