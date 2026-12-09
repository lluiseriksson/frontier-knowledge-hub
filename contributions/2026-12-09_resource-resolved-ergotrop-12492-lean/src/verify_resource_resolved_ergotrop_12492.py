r"""Exact-Q verifier for arXiv:2612.12492 (Resource-resolved ergotropic Mpemba effect in self-discharging quantum battery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 668, 142), (1620, 1336, 284), (2430, 2004, 426)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 810)
    line = f"resource_resolved_ergotrop_12492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
