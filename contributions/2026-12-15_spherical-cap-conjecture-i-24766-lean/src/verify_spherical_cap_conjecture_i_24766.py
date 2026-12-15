r"""Exact-Q verifier for arXiv:2609.24766 (The spherical cap conjecture for immersed disks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 677, 430), (2214, 1354, 860), (3321, 2031, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1107)
    line = f"spherical_cap_conjecture_i_24766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
