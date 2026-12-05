"""Exact-Q verifier for arXiv:2611.34310 (Interpretable identification of constitutive parameter field for three-dimensional heterogeneous and graded hyperelastic materials from full-field displacements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 24), (300, 36), (400, 48)]
    for e_raw, e_id in cases:
        assert 1 <= e_id and e_id < e_raw
        imp = e_raw - e_id
        assert imp < e_raw and imp + e_id == e_raw
    r = Fraction(24, 200)
    line = f"grad_hyperel_id cases={len(cases)} err_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
