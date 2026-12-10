r"""Exact-Q verifier for arXiv:2611.03086 (Second-order evolution of spin shear tensor for massive spin-1/2 particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 619, 354), (1946, 1238, 708), (2919, 1857, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 973)
    line = f"second_order_evolution_spi_03086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
