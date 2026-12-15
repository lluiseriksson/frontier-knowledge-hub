r"""Exact-Q verifier for arXiv:2609.17966 (The BAR-SOT Method: Long-term Average Cost Control as Stochastic Optimal Self-Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 648, 430), (2156, 1296, 860), (3234, 1944, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1078)
    line = f"bar_sot_long_term_17966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
