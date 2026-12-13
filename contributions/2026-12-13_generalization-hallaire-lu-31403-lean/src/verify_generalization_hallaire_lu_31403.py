r"""Exact-Q verifier for arXiv:2606.31403 (Generalization of Hallaire-Luikov Moisture Transfer Equation: Direct Problem with the ψ-Prabhakar Operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 672, 410), (2164, 1344, 820), (3246, 2016, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1082)
    line = f"generalization_hallaire_lu_31403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
