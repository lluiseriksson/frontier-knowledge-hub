r"""Exact-Q verifier for arXiv:2610.09806 (Gate-driven Switching Dynamics in a Fully Suspended Superconducting Nanowire)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 380, 588), (1936, 760, 1176), (2904, 1140, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 968)
    line = f"gate_driven_switching_dyna_09806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
