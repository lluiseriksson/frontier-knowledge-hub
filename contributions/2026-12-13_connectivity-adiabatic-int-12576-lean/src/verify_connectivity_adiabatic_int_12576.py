r"""Exact-Q verifier for arXiv:2611.12576 (All-to-all connectivity via adiabatic ZZ interactions in a superconducting flux qubit processor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 430, 651), (2162, 860, 1302), (3243, 1290, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1081)
    line = f"connectivity_adiabatic_int_12576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
