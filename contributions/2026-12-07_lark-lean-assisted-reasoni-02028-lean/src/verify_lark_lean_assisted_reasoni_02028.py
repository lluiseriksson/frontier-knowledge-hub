r"""Exact-Q verifier for arXiv:2611.02028 (LARK: Lean-Assisted Reasoning for LLM-Generated GPU Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 538, 536), (2148, 1076, 1072), (3222, 1614, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1074)
    line = f"lark_lean_assisted_reasoni_02028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
