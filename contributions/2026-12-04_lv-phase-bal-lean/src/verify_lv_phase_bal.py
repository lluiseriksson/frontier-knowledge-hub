"""Exact-Q verifier for arXiv:2612.05641 (LV distribution network customer-level 3-phase load balancing conservation)."""
import hashlib
from fractions import Fraction

def main():
    # Shifting customer load d from heavy phase L1 to light phase L2 (with 0 < d <= (L1 - L2)//2) preserves total load & cuts spread!
    cases = [(90, 50, 70, 15), (120, 60, 90, 25), (80, 40, 60, 20)]
    for l1, l2, l3, d in cases:
        l1p, l2p = l1 - d, l2 + d
        assert l1p + l2p + l3 == l1 + l2 + l3
        assert l2p <= l1p and (l1p - l2p) < (l1 - l2)
    r = Fraction((90 - 15) - (50 + 15), 90 - 50)
    line = f"lv_phase_bal cases={len(cases)} spread_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
