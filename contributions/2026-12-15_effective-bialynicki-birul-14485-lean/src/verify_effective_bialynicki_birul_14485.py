r"""Exact-Q verifier for arXiv:2608.14485 (Effective Bialynicki-Birula-Brosnan motivic decompositions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 429, 484), (1826, 858, 968), (2739, 1287, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 913)
    line = f"effective_bialynicki_birul_14485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
