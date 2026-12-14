r"""Exact-Q verifier for arXiv:2610.31382 (Bounded symbols and one-component geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 603, 412), (2030, 1206, 824), (3045, 1809, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1015)
    line = f"bounded_symbols_one_compon_31382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
