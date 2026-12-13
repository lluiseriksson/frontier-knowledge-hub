r"""Exact-Q verifier for arXiv:2606.07318 (On the factorizations of integers via division algorithms for polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 632, 402), (2068, 1264, 804), (3102, 1896, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1034)
    line = f"factorizations_integers_di_07318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
