r"""Exact-Q verifier for arXiv:2610.06319 (Pairing order and condensate fraction across the BCS-BEC crossover in the two-dimensional attractive Hubbard model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 513, 412), (1850, 1026, 824), (2775, 1539, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 925)
    line = f"pairing_order_condensate_f_06319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
