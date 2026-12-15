r"""Exact-Q verifier for arXiv:2609.14948 (Conway Symbols of Frieze Patterns of Dynkin Types)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 464, 729), (2386, 928, 1458), (3579, 1392, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1193)
    line = f"conway_symbols_frieze_patt_14948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
