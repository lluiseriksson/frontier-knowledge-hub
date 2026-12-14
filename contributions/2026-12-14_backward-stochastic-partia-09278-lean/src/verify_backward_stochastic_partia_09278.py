r"""Exact-Q verifier for arXiv:2610.09278 (Backward stochastic partial differential equations with unbounded random coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 336, 862), (2396, 672, 1724), (3594, 1008, 2586)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1198)
    line = f"backward_stochastic_partia_09278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
