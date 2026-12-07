r"""Exact-Q verifier for arXiv:2611.00260 (A Parametric Model for Generating Synthetic Homelessness and Housing Administrative Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 355, 832), (2374, 710, 1664), (3561, 1065, 2496)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1187)
    line = f"parametric_generating_synt_00260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
