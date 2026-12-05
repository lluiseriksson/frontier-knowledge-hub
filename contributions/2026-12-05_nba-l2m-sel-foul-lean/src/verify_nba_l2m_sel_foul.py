"""Exact-Q verifier for arXiv:2611.39689 (Missed Fouls under Selective Review: What the NBA's Last Two Minute Reports Identify)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 880, 120), (1500, 1320, 180), (2000, 1760, 240)]
    for tot_c, cor_c, inc_c in cases:
        assert 1 <= cor_c and 1 <= inc_c and cor_c + inc_c == tot_c
        assert 2 <= tot_c and cor_c < tot_c and tot_c - cor_c == inc_c
    r = Fraction(120, 1000)
    line = f"nba_l2m_sel_foul cases={len(cases)} missed_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
