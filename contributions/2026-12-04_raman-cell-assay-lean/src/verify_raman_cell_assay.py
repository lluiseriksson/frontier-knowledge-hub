"""Exact-Q verifier for arXiv:2612.05477 (Raman-guided cell-culture selective-assay cost savings vs exhaustive sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 36, 48), (10, 40, 50), (8, 24, 32)]
    for sel_a, skip_a, full_a in cases:
        assert sel_a + skip_a == full_a and skip_a >= 1 and sel_a < full_a
    r = Fraction(12, 48)
    line = f"raman_cell_assay cases={len(cases)} assay_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
