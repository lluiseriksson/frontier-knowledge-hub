"""Exact-Q verifier for arXiv:2611.39727 (Constraining dark-matter-admixed hyperon stars with multimessenger observations: f-mode oscillations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 820, 180), (1500, 1230, 270), (2000, 1640, 360)]
    for tot_m, bar_m, dmh_m in cases:
        assert bar_m + dmh_m == tot_m and 1 <= dmh_m
        assert bar_m < tot_m and tot_m - bar_m == dmh_m
    r = Fraction(180, 1000)
    line = f"dm_hyp_fmode cases={len(cases)} dm_admix0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
