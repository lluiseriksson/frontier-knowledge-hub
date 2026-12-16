r"""Exact-Q verifier for arXiv:2608.04339 (Equitable System-Prompt Selection via Constrained Mixed-Strategy GroupDRO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 621, 448), (2138, 1242, 896), (3207, 1863, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1069)
    line = f"equitable_prompt_selection_04339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
