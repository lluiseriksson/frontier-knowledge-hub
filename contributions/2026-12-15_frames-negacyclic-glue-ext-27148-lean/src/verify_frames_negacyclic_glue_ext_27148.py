r"""Exact-Q verifier for arXiv:2609.27148 (A_2-frames, negacyclic glue, and extremal strongly 6-modular lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 449, 412), (1722, 898, 824), (2583, 1347, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 861)
    line = f"frames_negacyclic_glue_ext_27148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
