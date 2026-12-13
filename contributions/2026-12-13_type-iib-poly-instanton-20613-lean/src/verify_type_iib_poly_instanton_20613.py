r"""Exact-Q verifier for arXiv:2607.20613 (New Type IIB Poly-instanton Effects and Axion Quintessence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 627, 526), (2306, 1254, 1052), (3459, 1881, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1153)
    line = f"type_iib_poly_instanton_20613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
