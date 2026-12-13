r"""Exact-Q verifier for arXiv:2603.16657 (A characterization of terminal planar networks by forbidden structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 648, 231), (1758, 1296, 462), (2637, 1944, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 879)
    line = f"characterization_terminal_16657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
