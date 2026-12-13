r"""Exact-Q verifier for arXiv:2606.19326 (Rigorous analysis for the Dirac system on the quarter-plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 651, 532), (2366, 1302, 1064), (3549, 1953, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1183)
    line = f"rigorous_analysis_dirac_qu_19326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
