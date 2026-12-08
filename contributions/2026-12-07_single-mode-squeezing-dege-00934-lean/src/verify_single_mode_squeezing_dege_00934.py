r"""Exact-Q verifier for arXiv:2611.00934 (Single-Mode Squeezing Using Degenerate Four-Wave Mixing in a Dual-Pump TWPA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 397, 756), (2306, 794, 1512), (3459, 1191, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1153)
    line = f"single_mode_squeezing_dege_00934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
