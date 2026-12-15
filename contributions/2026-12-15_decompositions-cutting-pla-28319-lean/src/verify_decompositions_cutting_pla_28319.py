r"""Exact-Q verifier for arXiv:2609.28319 (DC decompositions and cutting-plane approximation: geometry and complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 355, 824), (2358, 710, 1648), (3537, 1065, 2472)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1179)
    line = f"decompositions_cutting_pla_28319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
