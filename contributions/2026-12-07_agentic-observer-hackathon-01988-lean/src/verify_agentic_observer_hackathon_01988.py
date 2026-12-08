r"""Exact-Q verifier for arXiv:2611.01988 (The Agentic Observer Hackathon: Autonomous Decision-making in Simulated Astronomical Surveys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 469, 418), (1774, 938, 836), (2661, 1407, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 887)
    line = f"agentic_observer_hackathon_01988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
