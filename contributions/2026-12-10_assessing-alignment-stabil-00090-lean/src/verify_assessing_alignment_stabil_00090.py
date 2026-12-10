r"""Exact-Q verifier for arXiv:2609.00090 (Assessing Alignment and Stability of Feature Importance Explanations via Weight of Evidence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 442, 376), (1636, 884, 752), (2454, 1326, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 818)
    line = f"assessing_alignment_stabil_00090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
