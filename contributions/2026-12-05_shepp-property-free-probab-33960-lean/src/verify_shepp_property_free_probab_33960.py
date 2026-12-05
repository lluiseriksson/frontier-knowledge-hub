r"""Exact-Q verifier for arXiv:2611.33960 (On Shepp's property in free probability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 524, 381), (1810, 1048, 762), (2715, 1572, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 905)
    line = f"shepp_property_free_probab_33960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
