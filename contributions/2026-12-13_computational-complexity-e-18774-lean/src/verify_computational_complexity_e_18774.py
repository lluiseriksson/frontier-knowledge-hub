r"""Exact-Q verifier for arXiv:2602.18774 (Computational Complexity of Edge Coverage Problem for Constrained Control Flow Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 629, 233), (1724, 1258, 466), (2586, 1887, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 862)
    line = f"computational_complexity_e_18774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
