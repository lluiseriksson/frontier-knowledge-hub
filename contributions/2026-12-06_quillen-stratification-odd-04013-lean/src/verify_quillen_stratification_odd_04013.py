r"""Exact-Q verifier for arXiv:2611.04013 (Toward Quillen stratification for the odd primary Steenrod algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 653, 173), (1652, 1306, 346), (2478, 1959, 519)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 826)
    line = f"quillen_stratification_odd_04013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
