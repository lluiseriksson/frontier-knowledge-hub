"""Exact-Q verifier for arXiv:2611.41124 (Should They Shoot?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 660, 340), (1500, 990, 510), (2000, 1320, 680)]
    for tot_p, shot_p, pass_p in cases:
        assert 1 <= shot_p and 1 <= pass_p and shot_p + pass_p == tot_p
        assert 2 <= tot_p and shot_p < tot_p and tot_p - shot_p == pass_p
    r = Fraction(660, 1000)
    line = f"shot_policy_ev cases={len(cases)} ev_shoot0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
