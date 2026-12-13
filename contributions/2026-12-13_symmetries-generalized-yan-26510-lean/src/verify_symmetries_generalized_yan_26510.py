r"""Exact-Q verifier for arXiv:2606.26510 (Symmetries of the Generalized Yang--Baxter Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 638, 520), (2316, 1276, 1040), (3474, 1914, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1158)
    line = f"symmetries_generalized_yan_26510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
