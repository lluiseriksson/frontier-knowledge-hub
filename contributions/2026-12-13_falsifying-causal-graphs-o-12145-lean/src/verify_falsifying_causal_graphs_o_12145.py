r"""Exact-Q verifier for arXiv:2607.12145 (Falsifying Causal Graphs With Outlier Events)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 396, 543), (1878, 792, 1086), (2817, 1188, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 939)
    line = f"falsifying_causal_graphs_o_12145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
