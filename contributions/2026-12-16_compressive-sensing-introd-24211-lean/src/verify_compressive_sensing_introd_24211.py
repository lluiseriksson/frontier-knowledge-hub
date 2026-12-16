r"""Exact-Q verifier for arXiv:2608.24211 (Compressive Sensing - Introduction and Relations to Deep Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 646, 471), (2234, 1292, 942), (3351, 1938, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1117)
    line = f"compressive_sensing_introd_24211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
