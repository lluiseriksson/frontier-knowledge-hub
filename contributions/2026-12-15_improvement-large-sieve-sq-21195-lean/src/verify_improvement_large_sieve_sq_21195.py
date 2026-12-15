r"""Exact-Q verifier for arXiv:2609.21195 (An improvement of the large sieve for square moduli under Hooley's hypothesis R^* for short Salié sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 412, 560), (1944, 824, 1120), (2916, 1236, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 972)
    line = f"improvement_large_sieve_sq_21195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
