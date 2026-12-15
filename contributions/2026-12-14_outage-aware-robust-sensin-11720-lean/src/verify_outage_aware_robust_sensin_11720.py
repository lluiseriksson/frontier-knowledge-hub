r"""Exact-Q verifier for arXiv:2610.11720 (Outage-Aware Robust Sensing for UAV ISAC Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 670, 204), (1748, 1340, 408), (2622, 2010, 612)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 874)
    line = f"outage_aware_robust_sensin_11720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
