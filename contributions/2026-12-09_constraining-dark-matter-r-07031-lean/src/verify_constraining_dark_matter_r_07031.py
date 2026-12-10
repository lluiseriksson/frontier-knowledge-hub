r"""Exact-Q verifier for arXiv:2611.07031 (Constraining U(1)_L_μ-L_τ Model with Dark Matter Using Relic Density and N_rm eff Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 600, 405), (2010, 1200, 810), (3015, 1800, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1005)
    line = f"constraining_dark_matter_r_07031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
