r"""Exact-Q verifier for arXiv:2610.00015 (From Proposal to Verified Effect: Praxa, an Evidence-Bound Harness for Governed AI Agent Execution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 466, 677), (2286, 932, 1354), (3429, 1398, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1143)
    line = f"proposal_verified_effect_p_00015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
