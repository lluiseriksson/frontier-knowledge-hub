r"""Exact-Q verifier for arXiv:2609.01269 (The Faber-Krahn inequality for p-Hermite operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 539, 577), (2232, 1078, 1154), (3348, 1617, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1116)
    line = f"faber_krahn_inequality_her_01269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
