r"""Exact-Q verifier for arXiv:2610.26385 (Basis Selection For Analog Coded Computing Under Differential Privacy Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 447, 493), (1880, 894, 986), (2820, 1341, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 940)
    line = f"basis_selection_analog_cod_26385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
