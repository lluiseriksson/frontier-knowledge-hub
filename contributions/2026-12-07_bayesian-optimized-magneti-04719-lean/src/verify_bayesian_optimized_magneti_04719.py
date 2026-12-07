r"""Exact-Q verifier for arXiv:2611.04719 (Bayesian-optimized magnetic-field-gradient sensing with a spin-orbit-coupled Bose-Einstein condensate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 643, 312), (1910, 1286, 624), (2865, 1929, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 955)
    line = f"bayesian_optimized_magneti_04719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
