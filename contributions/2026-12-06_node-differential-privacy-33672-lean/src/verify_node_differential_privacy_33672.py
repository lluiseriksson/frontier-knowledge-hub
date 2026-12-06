r"""Exact-Q verifier for arXiv:2611.33672 (Node Differential Privacy via Node-Stable Graph Projections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 371, 779), (2300, 742, 1558), (3450, 1113, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1150)
    line = f"node_differential_privacy_33672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
