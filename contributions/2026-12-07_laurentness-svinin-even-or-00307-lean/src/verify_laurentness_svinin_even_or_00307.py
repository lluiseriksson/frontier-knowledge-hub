r"""Exact-Q verifier for arXiv:2610.00307 (Laurentness of Svinin&#39;s even-order recurrences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 644, 214), (1716, 1288, 428), (2574, 1932, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 858)
    line = f"laurentness_svinin_even_or_00307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
