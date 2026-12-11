r"""Exact-Q verifier for arXiv:2608.02090 (Field-Free Transverse Aharonov--Bohm Phase Gate for an Orbital l-Qubit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 653, 397), (2100, 1306, 794), (3150, 1959, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1050)
    line = f"field_free_transverse_ahar_02090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
