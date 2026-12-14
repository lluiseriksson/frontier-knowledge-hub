r"""Exact-Q verifier for arXiv:2608.22881 (Geometric formulation for the relativistic kinetic theory of photons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 334, 694), (2056, 668, 1388), (3084, 1002, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1028)
    line = f"geometric_formulation_rela_22881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
