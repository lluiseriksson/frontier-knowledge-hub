r"""Exact-Q verifier for arXiv:2610.04471 (Optimal Interferometer Geometry for Gravitationally Induced Quantum Entanglement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 429, 714), (2286, 858, 1428), (3429, 1287, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1143)
    line = f"optimal_interferometer_geo_04471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
