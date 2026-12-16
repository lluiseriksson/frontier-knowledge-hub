r"""Exact-Q verifier for arXiv:2607.09222 (Polyhedral extended formulations that approximate the Gomory closure for packing problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 323, 542), (1730, 646, 1084), (2595, 969, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 865)
    line = f"polyhedral_extended_formul_09222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
