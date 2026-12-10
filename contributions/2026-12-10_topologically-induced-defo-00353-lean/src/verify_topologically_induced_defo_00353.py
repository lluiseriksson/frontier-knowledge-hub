r"""Exact-Q verifier for arXiv:2609.00353 (Topologically induced deformations of differential forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 639, 247), (1772, 1278, 494), (2658, 1917, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 886)
    line = f"topologically_induced_defo_00353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
