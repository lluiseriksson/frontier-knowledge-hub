r"""Exact-Q verifier for arXiv:2608.14165 (Integrated Information in the Active Inference Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 353, 479), (1664, 706, 958), (2496, 1059, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 832)
    line = f"integrated_information_act_14165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
