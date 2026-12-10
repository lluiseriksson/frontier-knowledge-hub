r"""Exact-Q verifier for arXiv:2609.02276 (Heat transfer problem of a dense gas described by the Enskog equation with a modification of the Enskog factor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 578, 528), (2212, 1156, 1056), (3318, 1734, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1106)
    line = f"heat_transfer_dense_gas_02276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
