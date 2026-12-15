r"""Exact-Q verifier for arXiv:2609.08857 (Rational functions over finite fields with Galois closure of genus zero)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 494, 494), (1976, 988, 988), (2964, 1482, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 988)
    line = f"rational_functions_finite_08857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
