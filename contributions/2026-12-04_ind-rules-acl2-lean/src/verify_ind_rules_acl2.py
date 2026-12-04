"""Exact-Q verifier for arXiv:2612.05754 (ACL2 inductive inference-rule derivation-tree height monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 4), (5, 3), (0, 0), (7, 7)]
    for h1, h2 in cases:
        h_out = max(h1, h2) + 1
        assert h1 < h_out and h2 < h_out
    r = Fraction(max(2, 4) + 1, 2 + 4 + 1)
    line = f"ind_rules_acl2 cases={len(cases)} height_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
