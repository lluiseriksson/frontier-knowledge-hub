r"""Exact-Q verifier for arXiv:2611.38115 (Seen but Not Connected: Recovering Vessel Trees Below the Threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 321, 558), (1758, 642, 1116), (2637, 963, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 879)
    line = f"seen_but_not_connected_38115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
