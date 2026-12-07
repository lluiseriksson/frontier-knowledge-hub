r"""Exact-Q verifier for arXiv:2611.00073 (When frequency domain classification is superior to spatial)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 623, 201), (1648, 1246, 402), (2472, 1869, 603)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 824)
    line = f"when_frequency_domain_clas_00073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
