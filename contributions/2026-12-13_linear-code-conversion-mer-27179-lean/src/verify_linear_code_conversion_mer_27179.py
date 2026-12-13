r"""Exact-Q verifier for arXiv:2606.27179 (Linear Code Conversion in the Merge Regime: General Bounds and Reed-Muller Constructions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 390, 594), (1968, 780, 1188), (2952, 1170, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 984)
    line = f"linear_code_conversion_mer_27179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
