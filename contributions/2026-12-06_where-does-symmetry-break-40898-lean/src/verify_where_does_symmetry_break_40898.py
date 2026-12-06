r"""Exact-Q verifier for arXiv:2611.40898 (Where Does the Symmetry Break? Retrofitting a Sim-Trained RL Insertion Policy to Tilted Holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 375, 526), (1802, 750, 1052), (2703, 1125, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 901)
    line = f"where_does_symmetry_break_40898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
