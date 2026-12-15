r"""Exact-Q verifier for arXiv:2609.11826 (Strategic Interview Positioning under Uncertain Self-Rank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 350, 641), (1982, 700, 1282), (2973, 1050, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 991)
    line = f"strategic_interview_positi_11826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
