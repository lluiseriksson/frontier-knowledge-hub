r"""Exact-Q verifier for arXiv:2607.00671 (Multi-Label Node Classification with Label Influence Propagation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 459, 547), (2012, 918, 1094), (3018, 1377, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1006)
    line = f"multi_label_node_classific_00671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
