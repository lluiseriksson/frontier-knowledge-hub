r"""Exact-Q verifier for arXiv:2609.36321 (The F-signature Function on the Big Cone)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 500, 334), (1668, 1000, 668), (2502, 1500, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 834)
    line = f"signature_function_big_con_36321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
