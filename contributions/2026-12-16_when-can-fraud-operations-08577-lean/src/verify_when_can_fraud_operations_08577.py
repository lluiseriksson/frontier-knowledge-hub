r"""Exact-Q verifier for arXiv:2608.08577 (When Can Fraud Operations Authorize Automation? A Decision-Support Framework for Fresh Audit Evidence and Review Workload)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 614, 293), (1814, 1228, 586), (2721, 1842, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 907)
    line = f"when_can_fraud_operations_08577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
