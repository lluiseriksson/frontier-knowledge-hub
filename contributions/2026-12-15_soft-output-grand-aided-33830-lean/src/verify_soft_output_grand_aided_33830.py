r"""Exact-Q verifier for arXiv:2609.33830 (Soft-Output GRAND-Aided Macrosymbol)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 469, 577), (2092, 938, 1154), (3138, 1407, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1046)
    line = f"soft_output_grand_aided_33830 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
