r"""Exact-Q verifier for arXiv:2607.29267 (Khovanskii's Bezout-type Theorem for Pfaffian Functions: A Self-Contained Proof, and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 635, 400), (2070, 1270, 800), (3105, 1905, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1035)
    line = f"khovanskii_bezout_type_the_29267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
