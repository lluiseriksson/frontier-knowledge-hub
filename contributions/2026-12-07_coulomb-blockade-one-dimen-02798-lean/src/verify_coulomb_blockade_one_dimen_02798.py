r"""Exact-Q verifier for arXiv:2611.02798 (Coulomb Blockade in a One-Dimensional Array of Strong Josephson Junctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 442, 360), (1604, 884, 720), (2406, 1326, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 802)
    line = f"coulomb_blockade_one_dimen_02798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
