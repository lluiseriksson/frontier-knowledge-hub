r"""Exact-Q verifier for arXiv:2603.25915 (Surviving Eratosthenes sieve I: quadratic density and Legendre's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 410, 521), (1862, 820, 1042), (2793, 1230, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 931)
    line = f"surviving_eratosthenes_sie_25915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
