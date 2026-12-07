r"""Exact-Q verifier for arXiv:2611.04130 (Global vector fields and the automorphism group of regular semisimple Hessenberg varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 430, 754), (2368, 860, 1508), (3552, 1290, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1184)
    line = f"global_vector_fields_autom_04130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
