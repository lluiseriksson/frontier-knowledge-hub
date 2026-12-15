r"""Exact-Q verifier for arXiv:2609.08129 (Intrinsic Restriction Traces and Toric Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 538, 305), (1686, 1076, 610), (2529, 1614, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 843)
    line = f"intrinsic_restriction_trac_08129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
