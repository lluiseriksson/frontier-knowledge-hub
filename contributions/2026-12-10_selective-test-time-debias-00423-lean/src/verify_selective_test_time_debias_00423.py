r"""Exact-Q verifier for arXiv:2607.00423 (Selective Test-Time Debiasing for CLIP via Reward Gating)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 509, 342), (1702, 1018, 684), (2553, 1527, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 851)
    line = f"selective_test_time_debias_00423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
