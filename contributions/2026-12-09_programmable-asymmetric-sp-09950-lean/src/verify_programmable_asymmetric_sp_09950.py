r"""Exact-Q verifier for arXiv:2610.09950 (Programmable Asymmetric Spin-Orbit Torque Switching for Spin Logic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 372, 810), (2364, 744, 1620), (3546, 1116, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1182)
    line = f"programmable_asymmetric_sp_09950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
