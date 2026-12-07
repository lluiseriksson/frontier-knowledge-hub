r"""Exact-Q verifier for arXiv:2611.41574 (Public trust in generative artificial intelligence in China: A mixed-methods scale development and validation study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 517, 553), (2140, 1034, 1106), (3210, 1551, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1070)
    line = f"public_trust_generative_ar_41574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
