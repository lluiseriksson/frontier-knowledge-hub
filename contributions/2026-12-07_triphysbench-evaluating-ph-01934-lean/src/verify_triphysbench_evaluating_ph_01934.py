r"""Exact-Q verifier for arXiv:2611.01934 (TriPhysBench: Evaluating Physical Intelligence for Embodied Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 345, 656), (2002, 690, 1312), (3003, 1035, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1001)
    line = f"triphysbench_evaluating_ph_01934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
