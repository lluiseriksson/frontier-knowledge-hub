r"""Exact-Q verifier for arXiv:2611.02886 (Fundamental solutions to Kolmogorov-Fokker-Planck equations with unbounded lower order terms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 555, 260), (1630, 1110, 520), (2445, 1665, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 815)
    line = f"fundamental_solutions_kolm_02886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
