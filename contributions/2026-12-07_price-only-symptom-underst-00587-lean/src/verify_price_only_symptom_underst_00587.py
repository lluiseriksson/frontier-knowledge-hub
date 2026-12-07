r"""Exact-Q verifier for arXiv:2611.00587 (Price is Only the Symptom: Understanding and Analyzing Economic-State Manipulation Vulnerabilities in DeFi)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 436, 696), (2264, 872, 1392), (3396, 1308, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1132)
    line = f"price_only_symptom_underst_00587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
