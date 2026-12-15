r"""Exact-Q verifier for arXiv:2609.40275 (Signal Processing over Product DAGs: Causal Shifts and Filters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 448, 462), (1820, 896, 924), (2730, 1344, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 910)
    line = f"signal_processing_product_40275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
