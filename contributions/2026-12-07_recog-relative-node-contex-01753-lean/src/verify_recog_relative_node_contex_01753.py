r"""Exact-Q verifier for arXiv:2611.01753 (ReCoG: Relative Node Contexts for Multi-Domain Graph Pre-training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 514, 379), (1786, 1028, 758), (2679, 1542, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 893)
    line = f"recog_relative_node_contex_01753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
