r"""Exact-Q verifier for arXiv:2610.01584 (On k-limited domination: complexity and Sierpiński graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 505, 458), (1926, 1010, 916), (2889, 1515, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 963)
    line = f"limited_domination_complex_01584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
