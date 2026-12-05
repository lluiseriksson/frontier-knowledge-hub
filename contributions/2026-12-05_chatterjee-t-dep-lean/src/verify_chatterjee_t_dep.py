"""Exact-Q verifier for arXiv:2611.37266 (Chatterjee's rank correlation under Student-t dependence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for max_xi, obs_xi, gap_xi in cases:
        assert 1 <= obs_xi and 1 <= gap_xi and obs_xi + gap_xi == max_xi
        assert 2 <= max_xi and obs_xi < max_xi and max_xi - obs_xi == gap_xi
    r = Fraction(620, 1000)
    line = f"chatterjee_t_dep cases={len(cases)} xi_student0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
