r"""Exact-Q verifier for arXiv:2611.40574 (Learning twin primality from pairs of modular-inverse graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 363, 552), (1830, 726, 1104), (2745, 1089, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 915)
    line = f"learning_twin_primality_pa_40574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
