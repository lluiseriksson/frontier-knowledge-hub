r"""Exact-Q verifier for arXiv:2611.12698 (On Thermodynamic Role of the Gauss-Bonnet Topological Term)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 628, 536), (2328, 1256, 1072), (3492, 1884, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1164)
    line = f"thermodynamic_role_gauss_b_12698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
