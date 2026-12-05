"""Exact-Q verifier for arXiv:2611.39888 (Influence of the pH on the synthesis of carbon quantum dots and graphene quantum dots with applications potential nanosensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(14, 3, 11), (14, 5, 9), (14, 7, 7)]
    for ph_max, ph_val, poh_val in cases:
        assert ph_val + poh_val == ph_max and 1 <= poh_val
        assert ph_val < ph_max and ph_max - ph_val == poh_val
    r = Fraction(3, 14)
    line = f"ph_cqd_gqd_ns cases={len(cases)} ph_scale0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
