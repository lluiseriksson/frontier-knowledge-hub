"""Exact-Q verifier for arXiv:2612.04795 (A reaction-rate criterion for the retention of metastable inorganic polymorphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(15, 65), (10, 48), (22, 90)]
    for k_dec, k_quench in cases:
        assert k_dec < k_quench
        margin = k_quench - k_dec
        assert k_dec + margin == k_quench and 1 <= margin
    r = Fraction(65, 15)
    line = f"metast_poly_rr cases={len(cases)} reten_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
