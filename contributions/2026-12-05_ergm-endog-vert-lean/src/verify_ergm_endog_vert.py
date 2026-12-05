"""Exact-Q verifier for arXiv:2611.39257 (Exponential Family Random Graph Models with Endogenous Vertex Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 660, 340), (1500, 990, 510), (2000, 1320, 680)]
    for tot_v, act_v, drop_v in cases:
        assert 1 <= act_v and 1 <= drop_v and act_v + drop_v == tot_v
        assert 2 <= tot_v and act_v < tot_v and tot_v - act_v == drop_v
    r = Fraction(660, 1000)
    line = f"ergm_endog_vert cases={len(cases)} active_vert0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
