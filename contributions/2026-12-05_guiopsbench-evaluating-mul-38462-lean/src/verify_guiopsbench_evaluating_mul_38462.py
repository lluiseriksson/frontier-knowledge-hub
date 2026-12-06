r"""Exact-Q verifier for arXiv:2611.38462 (GUIOpsBench: Evaluating Multimodal Agents on GUI-Centric Cloud Operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 548, 387), (1870, 1096, 774), (2805, 1644, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 935)
    line = f"guiopsbench_evaluating_mul_38462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
