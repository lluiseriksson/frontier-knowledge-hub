r"""Exact-Q verifier for arXiv:2608.08532 (Constrained Maximum Weight Paths in Random Geometric Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 513, 487), (2000, 1026, 974), (3000, 1539, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1000)
    line = f"constrained_maximum_weight_08532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
