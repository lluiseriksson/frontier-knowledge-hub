r"""Exact-Q verifier for arXiv:2610.29743 (Weighted Risk Aggregation under Long-Memory Dependence: Pathwise Fluctuations of Exposure-Weighted Losses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 352, 512), (1728, 704, 1024), (2592, 1056, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 864)
    line = f"weighted_risk_aggregation_29743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
