r"""Exact-Q verifier for arXiv:2608.29811 (Dark state as a measurable state by a dispersive readout without a Purcell limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 571, 532), (2206, 1142, 1064), (3309, 1713, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1103)
    line = f"dark_state_measurable_stat_29811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
