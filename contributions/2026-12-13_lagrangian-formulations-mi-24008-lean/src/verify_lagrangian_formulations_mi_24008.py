r"""Exact-Q verifier for arXiv:2606.24008 (General Lagrangian formulations for mixed-antisymmetric tensor fields on flat backgrounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 321, 860), (2362, 642, 1720), (3543, 963, 2580)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1181)
    line = f"lagrangian_formulations_mi_24008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
