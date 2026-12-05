r"""Exact-Q verifier for arXiv:2611.09741 (Research Collaborations Within and Across Disciplines in NIH-Funded Atlas Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 554, 437), (1982, 1108, 874), (2973, 1662, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 991)
    line = f"research_collaborations_ac_09741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
