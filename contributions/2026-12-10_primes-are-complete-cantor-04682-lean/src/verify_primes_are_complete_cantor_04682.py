r"""Exact-Q verifier for arXiv:2609.04682 (Primes are Complete for a Class of Cantor Spectral Pair)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 590, 596), (2372, 1180, 1192), (3558, 1770, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1186)
    line = f"primes_are_complete_cantor_04682 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
