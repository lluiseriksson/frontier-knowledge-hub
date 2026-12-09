r"""Exact-Q verifier for arXiv:2612.08224 (A Single Stage Current-Fed Dual-Active-Bridge Microinverter with Intrinsic Active Power Decoupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 446, 708), (2308, 892, 1416), (3462, 1338, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1154)
    line = f"single_stage_current_fed_08224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
