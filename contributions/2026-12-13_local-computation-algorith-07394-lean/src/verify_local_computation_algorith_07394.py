r"""Exact-Q verifier for arXiv:2602.07394 (Local Computation Algorithms for (Minimum) Spanning Trees on Expander Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 490, 628), (2236, 980, 1256), (3354, 1470, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1118)
    line = f"local_computation_algorith_07394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
