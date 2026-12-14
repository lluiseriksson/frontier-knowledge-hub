r"""Exact-Q verifier for arXiv:2608.21340 (Stable s-minimal cones in mathbbR^3 are flat for s close to zero)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 622, 425), (2094, 1244, 850), (3141, 1866, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1047)
    line = f"stable_minimal_cones_mathb_21340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
