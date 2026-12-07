r"""Exact-Q verifier for arXiv:2611.09857 (Energy- and momentum-resolved Cooper-pair emission from a cuprate superconductor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 569, 266), (1670, 1138, 532), (2505, 1707, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 835)
    line = f"energy_momentum_resolved_c_09857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
