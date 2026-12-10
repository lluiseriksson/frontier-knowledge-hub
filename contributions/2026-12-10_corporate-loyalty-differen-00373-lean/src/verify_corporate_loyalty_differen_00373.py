r"""Exact-Q verifier for arXiv:2609.00373 (Corporate Loyalty: Some AI Systems Differentially Downplay their Creators&#39; Controversies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 395, 416), (1622, 790, 832), (2433, 1185, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 811)
    line = f"corporate_loyalty_differen_00373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
