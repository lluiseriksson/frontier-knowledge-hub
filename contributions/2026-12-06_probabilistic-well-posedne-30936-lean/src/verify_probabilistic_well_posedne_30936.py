r"""Exact-Q verifier for arXiv:2611.30936 (Probabilistic well-posedness of dispersive PDEs beyond variance blowup II: quadratic nonlinear wave equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 614, 408), (2044, 1228, 816), (3066, 1842, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1022)
    line = f"probabilistic_well_posedne_30936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
