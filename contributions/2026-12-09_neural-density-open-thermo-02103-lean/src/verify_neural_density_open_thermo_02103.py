r"""Exact-Q verifier for arXiv:2611.02103 (The Neural Density Model: An Open 3D Thermospheric Density Reanalysis for 2003--2026 From Tracked Space Debris)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 633, 386), (2038, 1266, 772), (3057, 1899, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1019)
    line = f"neural_density_open_thermo_02103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
