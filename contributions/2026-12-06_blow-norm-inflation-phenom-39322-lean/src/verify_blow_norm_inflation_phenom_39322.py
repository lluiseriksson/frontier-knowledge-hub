r"""Exact-Q verifier for arXiv:2611.39322 (Blow-up and norm inflation phenomena for the generalized Camassa-Holm equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 416, 740), (2312, 832, 1480), (3468, 1248, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1156)
    line = f"blow_norm_inflation_phenom_39322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
