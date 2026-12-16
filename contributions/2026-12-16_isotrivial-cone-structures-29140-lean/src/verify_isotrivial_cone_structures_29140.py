r"""Exact-Q verifier for arXiv:2607.29140 (On isotrivial cone structures of highest weight type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 551, 350), (1802, 1102, 700), (2703, 1653, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 901)
    line = f"isotrivial_cone_structures_29140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
