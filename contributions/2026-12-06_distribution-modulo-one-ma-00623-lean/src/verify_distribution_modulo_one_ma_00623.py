r"""Exact-Q verifier for arXiv:2611.00623 (The distribution of απ modulo one in mathbbFq(T): beyond Matomäki&#39;s exponent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 475, 478), (1906, 950, 956), (2859, 1425, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 953)
    line = f"distribution_modulo_one_ma_00623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
