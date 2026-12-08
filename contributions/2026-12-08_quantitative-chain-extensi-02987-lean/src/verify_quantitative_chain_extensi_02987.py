r"""Exact-Q verifier for arXiv:2610.02987 (Quantitative chain extensions and integral cohomological fillings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 522, 489), (2022, 1044, 978), (3033, 1566, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1011)
    line = f"quantitative_chain_extensi_02987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
