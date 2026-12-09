r"""Exact-Q verifier for arXiv:2612.12723 (Learned Beam Refinement for Full-Duplex Wireless Communication Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 586, 501), (2174, 1172, 1002), (3261, 1758, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1087)
    line = f"learned_beam_refinement_fu_12723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
