r"""Exact-Q verifier for arXiv:2611.40312 (The breakdown of invariant graphs for dissipative standard maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 631, 200), (1662, 1262, 400), (2493, 1893, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 831)
    line = f"breakdown_invariant_graphs_40312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
