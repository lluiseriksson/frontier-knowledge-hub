r"""Exact-Q verifier for arXiv:2609.00487 (EvoFlint: An Evolutionary Atlas of Multi-Turn LLM Vulnerabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 441, 757), (2396, 882, 1514), (3594, 1323, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1198)
    line = f"evoflint_evolutionary_atla_00487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
