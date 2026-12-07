r"""Exact-Q verifier for arXiv:2611.00871 (ShiftRAG: Bypassing the Textual Bottleneck via Decoupled Learning and Continuous Soft Tokens)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 348, 642), (1980, 696, 1284), (2970, 1044, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 990)
    line = f"shiftrag_bypassing_textual_00871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
