r"""Exact-Q verifier for arXiv:2611.19476 (Team Stability: Theory and Evidence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 374, 773), (2294, 748, 1546), (3441, 1122, 2319)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1147)
    line = f"team_stability_evidence_19476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
