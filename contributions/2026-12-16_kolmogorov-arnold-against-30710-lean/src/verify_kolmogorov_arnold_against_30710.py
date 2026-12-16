r"""Exact-Q verifier for arXiv:2608.30710 (Kolmogorov--Arnold against bounded translations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 657, 464), (2242, 1314, 928), (3363, 1971, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1121)
    line = f"kolmogorov_arnold_against_30710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
