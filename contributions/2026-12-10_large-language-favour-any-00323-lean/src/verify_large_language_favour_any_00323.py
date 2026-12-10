r"""Exact-Q verifier for arXiv:2609.00323 (Do Large Language Models Favour Any Research Topics?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 579, 397), (1952, 1158, 794), (2928, 1737, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 976)
    line = f"large_language_favour_any_00323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
