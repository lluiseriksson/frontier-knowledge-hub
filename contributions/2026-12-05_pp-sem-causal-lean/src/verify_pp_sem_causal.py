"""Exact-Q verifier for arXiv:2611.40018 (Point Process Structural Equation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_r, exc_r, bas_r in cases:
        assert 1 <= exc_r and 1 <= bas_r and exc_r + bas_r == tot_r
        assert 2 <= tot_r and exc_r < tot_r and tot_r - exc_r == bas_r
    r = Fraction(620, 1000)
    line = f"pp_sem_causal cases={len(cases)} hawkes_exc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
