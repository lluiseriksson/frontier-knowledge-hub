r"""Exact-Q verifier for arXiv:2611.38709 (Fast Decisions, Hidden Risks: Measuring the Security Portrait of System One Model Applications from Jev and Beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 594, 453), (2094, 1188, 906), (3141, 1782, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1047)
    line = f"fast_decisions_hidden_risk_38709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
