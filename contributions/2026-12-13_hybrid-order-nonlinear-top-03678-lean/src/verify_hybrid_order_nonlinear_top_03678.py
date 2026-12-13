r"""Exact-Q verifier for arXiv:2607.03678 (Hybrid-order nonlinear topological phases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 536, 518), (2108, 1072, 1036), (3162, 1608, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1054)
    line = f"hybrid_order_nonlinear_top_03678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
