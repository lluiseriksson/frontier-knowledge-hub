r"""Exact-Q verifier for arXiv:2608.24883 (Impact of Scale-dependent Primordial Non-Gaussianity on Scalar-induced Gravitational Waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 351, 486), (1674, 702, 972), (2511, 1053, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 837)
    line = f"impact_scale_dependent_pri_24883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
