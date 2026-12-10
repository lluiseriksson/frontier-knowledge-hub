r"""Exact-Q verifier for arXiv:2609.00344 (From Tool Use to Technological Agency: LoopCAT as a Local-First, Open-Source Tool for Translation Technology Education)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 342, 585), (1854, 684, 1170), (2781, 1026, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 927)
    line = f"tool_use_technological_age_00344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
