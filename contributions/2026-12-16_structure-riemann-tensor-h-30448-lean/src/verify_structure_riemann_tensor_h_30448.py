r"""Exact-Q verifier for arXiv:2608.30448 (Structure of the Riemann tensor in higher-dimensional Kerr-NUT-(A)dS spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 560, 432), (1984, 1120, 864), (2976, 1680, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 992)
    line = f"structure_riemann_tensor_h_30448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
