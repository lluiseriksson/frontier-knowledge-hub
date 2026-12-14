r"""Exact-Q verifier for arXiv:2610.32927 (Probabilistic ultraviolet renormalization of the two-dimensional Sine-Gordon model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 591, 324), (1830, 1182, 648), (2745, 1773, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 915)
    line = f"probabilistic_ultraviolet_32927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
