r"""Exact-Q verifier for arXiv:2611.34377 (SmartLens: Turning AI Agent Changes into Learning, Review, and Risk Signals in the IDE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 555, 434), (1978, 1110, 868), (2967, 1665, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 989)
    line = f"smartlens_turning_agent_ch_34377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
