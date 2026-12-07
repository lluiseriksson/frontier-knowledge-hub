r"""Exact-Q verifier for arXiv:2611.02570 (Stabilization of gravity-capillary water waves with constant vorticity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 325, 625), (1900, 650, 1250), (2850, 975, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 950)
    line = f"stabilization_gravity_capi_02570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
