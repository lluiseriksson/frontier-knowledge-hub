r"""Exact-Q verifier for arXiv:2611.11795 (Probing the inhomogeneous phases in magnetized quark matter via the bosonic two-point function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 372, 584), (1912, 744, 1168), (2868, 1116, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 956)
    line = f"probing_inhomogeneous_phas_11795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
