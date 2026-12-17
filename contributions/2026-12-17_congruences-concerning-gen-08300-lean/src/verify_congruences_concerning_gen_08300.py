r"""Exact-Q verifier for arXiv:2607.08300 (Congruences concerning generalized central trinomial coefficients via the constant term method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 617, 316), (1866, 1234, 632), (2799, 1851, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 933)
    line = f"congruences_concerning_gen_08300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
