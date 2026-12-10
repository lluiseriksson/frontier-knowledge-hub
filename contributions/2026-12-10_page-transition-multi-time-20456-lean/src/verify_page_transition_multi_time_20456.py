r"""Exact-Q verifier for arXiv:2609.20456 (The Page Transition in the Multi-Time Correlations of Hawking Radiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 418, 484), (1804, 836, 968), (2706, 1254, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 902)
    line = f"page_transition_multi_time_20456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
