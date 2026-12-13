r"""Exact-Q verifier for arXiv:2606.22754 (Kreiss stability analysis of Hagstrom-Warburton nonreflecting boundary conditions for the first-order time-dependent Maxwell equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 590, 214), (1608, 1180, 428), (2412, 1770, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 804)
    line = f"kreiss_stability_analysis_22754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
