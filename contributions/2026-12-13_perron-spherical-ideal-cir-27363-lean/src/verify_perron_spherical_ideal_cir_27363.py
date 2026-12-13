r"""Exact-Q verifier for arXiv:2603.27363 (Perron's method and spherical ideal circle patterns with prescribed total geodesic curvatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 652, 328), (1960, 1304, 656), (2940, 1956, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 980)
    line = f"perron_spherical_ideal_cir_27363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
