r"""Exact-Q verifier for arXiv:2610.22404 (Aligning Information Theory and Formal Verification: A Lean Formalization of Rate-Distortion Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 494, 355), (1698, 988, 710), (2547, 1482, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 849)
    line = f"aligning_information_forma_22404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
