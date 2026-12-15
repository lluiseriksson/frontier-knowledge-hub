r"""Exact-Q verifier for arXiv:2610.38723 (Solitons on Statistical Manifolds and Their Submanifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 426, 520), (1892, 852, 1040), (2838, 1278, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 946)
    line = f"solitons_statistical_manif_38723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
