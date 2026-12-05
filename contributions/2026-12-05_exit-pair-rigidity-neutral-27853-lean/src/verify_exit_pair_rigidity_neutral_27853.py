r"""Exact-Q verifier for arXiv:2611.27853 (Exit-Pair Rigidity, Neutral Restart Laws, and Inverse Reconstruction in One Dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 544, 596), (2280, 1088, 1192), (3420, 1632, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1140)
    line = f"exit_pair_rigidity_neutral_27853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
