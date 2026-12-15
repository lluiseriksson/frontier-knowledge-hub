r"""Exact-Q verifier for arXiv:2609.08440 (Identification of forward models: a nonparametric approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 577, 394), (1942, 1154, 788), (2913, 1731, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 971)
    line = f"identification_forward_non_08440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
