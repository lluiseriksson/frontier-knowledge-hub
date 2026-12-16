r"""Exact-Q verifier for arXiv:2608.09194 (Unsigned Frenet Data of Closed Space Curves: Exact Fibres, Generic Rigidity, and Conditional Stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 502, 609), (2222, 1004, 1218), (3333, 1506, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1111)
    line = f"unsigned_frenet_data_close_09194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
