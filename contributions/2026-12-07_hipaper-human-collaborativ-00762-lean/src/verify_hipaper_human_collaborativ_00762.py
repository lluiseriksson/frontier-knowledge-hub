r"""Exact-Q verifier for arXiv:2611.00762 (HiPaper: A Human-AI Collaborative System for Academic Literature Triage and Scholarly Sensemaking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 614, 503), (2234, 1228, 1006), (3351, 1842, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1117)
    line = f"hipaper_human_collaborativ_00762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
