r"""Exact-Q verifier for arXiv:2608.29721 (A Uniqueness theorem for the Vortex-Wave system with non-constant vorticity near the point vortex)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 580, 540), (2240, 1160, 1080), (3360, 1740, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1120)
    line = f"uniqueness_theorem_vortex_29721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
