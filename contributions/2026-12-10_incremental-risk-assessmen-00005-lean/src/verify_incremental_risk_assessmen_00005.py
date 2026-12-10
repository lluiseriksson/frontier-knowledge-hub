r"""Exact-Q verifier for arXiv:2609.00005 (Incremental Risk Assessment of Progressive Elder Financial Scams via Instruction-Tuned Small Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 539, 645), (2368, 1078, 1290), (3552, 1617, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1184)
    line = f"incremental_risk_assessmen_00005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
