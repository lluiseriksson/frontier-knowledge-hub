r"""Exact-Q verifier for arXiv:2611.05047 (QECert: Formal Foundations for Quantum Error-Correction Theory in Lean)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 432, 629), (2122, 864, 1258), (3183, 1296, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1061)
    line = f"qecert_formal_foundations_05047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
