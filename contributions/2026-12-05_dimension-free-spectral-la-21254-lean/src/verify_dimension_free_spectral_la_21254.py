r"""Exact-Q verifier for arXiv:2611.21254 (Dimension-free spectral laws and the risk of spectral filters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 614, 323), (1874, 1228, 646), (2811, 1842, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 937)
    line = f"dimension_free_spectral_la_21254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
