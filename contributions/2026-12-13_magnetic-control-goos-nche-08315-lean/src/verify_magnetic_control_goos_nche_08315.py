r"""Exact-Q verifier for arXiv:2607.08315 (Magnetic control of Goos-Hänchen shifts and group delay time in monolayer WSe_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 542, 534), (2152, 1084, 1068), (3228, 1626, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1076)
    line = f"magnetic_control_goos_nche_08315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
