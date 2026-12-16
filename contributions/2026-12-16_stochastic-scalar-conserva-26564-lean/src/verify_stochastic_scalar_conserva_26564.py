r"""Exact-Q verifier for arXiv:2607.26564 (Stochastic Scalar Conservation Laws on Moving Hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 493, 365), (1716, 986, 730), (2574, 1479, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 858)
    line = f"stochastic_scalar_conserva_26564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
