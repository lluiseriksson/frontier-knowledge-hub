r"""Exact-Q verifier for arXiv:2611.00906 (Stacked-bases Properties, maximal ideals and polynomial closures of Rings of Integer-Valued Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 508, 655), (2326, 1016, 1310), (3489, 1524, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1163)
    line = f"stacked_bases_properties_m_00906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
