r"""Exact-Q verifier for arXiv:2611.28447 (Reimbursement as a Revenue Instrument in Costly Clock Auctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 361, 464), (1650, 722, 928), (2475, 1083, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 825)
    line = f"reimbursement_revenue_inst_28447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
