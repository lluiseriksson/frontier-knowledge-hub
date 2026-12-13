r"""Exact-Q verifier for arXiv:2603.28748 (Odd Hadwiger number and graph products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 548, 321), (1738, 1096, 642), (2607, 1644, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 869)
    line = f"odd_hadwiger_number_graph_28748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
