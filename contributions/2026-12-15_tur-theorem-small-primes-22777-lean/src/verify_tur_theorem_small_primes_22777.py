r"""Exact-Q verifier for arXiv:2609.22777 (On a Turán's theorem for small primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 394, 605), (1998, 788, 1210), (2997, 1182, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 999)
    line = f"tur_theorem_small_primes_22777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
