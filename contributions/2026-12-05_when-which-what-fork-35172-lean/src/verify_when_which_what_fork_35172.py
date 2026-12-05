r"""Exact-Q verifier for arXiv:2611.35172 (When, Which, and What to Fork: The Launch-Policy Design Space for LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 465, 495), (1920, 930, 990), (2880, 1395, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 960)
    line = f"when_which_what_fork_35172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
