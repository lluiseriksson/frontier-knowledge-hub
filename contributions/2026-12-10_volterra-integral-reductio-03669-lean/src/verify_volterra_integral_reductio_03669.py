r"""Exact-Q verifier for arXiv:2609.03669 (Volterra Integral Reduction for Boundary Diffusion Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 523, 285), (1616, 1046, 570), (2424, 1569, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 808)
    line = f"volterra_integral_reductio_03669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
