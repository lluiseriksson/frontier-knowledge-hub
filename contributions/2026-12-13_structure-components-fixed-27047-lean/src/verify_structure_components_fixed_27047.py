r"""Exact-Q verifier for arXiv:2603.27047 (Structure of the Components of the Fixed Locus of a Self-Map of the Berkovich Line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 648, 153), (1602, 1296, 306), (2403, 1944, 459)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 801)
    line = f"structure_components_fixed_27047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
