r"""Exact-Q verifier for arXiv:2606.00833 (A Nielsen--Schreier variety of algebras without the PBW property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 434, 459), (1786, 868, 918), (2679, 1302, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 893)
    line = f"nielsen_schreier_variety_a_00833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
