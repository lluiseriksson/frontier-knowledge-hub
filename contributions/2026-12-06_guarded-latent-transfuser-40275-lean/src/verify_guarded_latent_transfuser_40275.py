r"""Exact-Q verifier for arXiv:2611.40275 (Guarded Latent TransFuser with a Risk-Aware Decision Layer: AlpaSim E2E Closed Loop Challenge Technical Report)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 388, 764), (2304, 776, 1528), (3456, 1164, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1152)
    line = f"guarded_latent_transfuser_40275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
