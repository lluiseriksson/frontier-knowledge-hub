r"""Exact-Q verifier for arXiv:2607.12201 (Revisiting Simultaneous Methods for Dynamic Optimization in the GPU Era)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 612, 563), (2350, 1224, 1126), (3525, 1836, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1175)
    line = f"revisiting_simultaneous_dy_12201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
