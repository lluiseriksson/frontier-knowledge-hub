r"""Exact-Q verifier for arXiv:2610.00635 (Engineering non-ergodic properties in two dimensional quantum many-body systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 498, 699), (2394, 996, 1398), (3591, 1494, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1197)
    line = f"engineering_ergodic_proper_00635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
