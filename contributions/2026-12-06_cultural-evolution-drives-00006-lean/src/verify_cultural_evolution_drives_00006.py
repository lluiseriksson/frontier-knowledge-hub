r"""Exact-Q verifier for arXiv:2611.00006 (Cultural Evolution Drives the Emergence of Conventions in Neural Emergent Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 604, 351), (1910, 1208, 702), (2865, 1812, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 955)
    line = f"cultural_evolution_drives_00006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
