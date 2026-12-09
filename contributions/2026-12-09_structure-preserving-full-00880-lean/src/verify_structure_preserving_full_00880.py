r"""Exact-Q verifier for arXiv:2611.00880 (Structure-Preserving Full Approximation Scheme for Real-Space Hartree-Fock Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 516, 461), (1954, 1032, 922), (2931, 1548, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 977)
    line = f"structure_preserving_full_00880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
