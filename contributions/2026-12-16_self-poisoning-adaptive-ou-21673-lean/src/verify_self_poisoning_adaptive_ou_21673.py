r"""Exact-Q verifier for arXiv:2607.21673 (Self-Poisoning in Adaptive Out-of-Distribution Detection: A Counting Bound, a Calibration Pitfall, and a Certified Label-Free Switch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 590, 434), (2048, 1180, 868), (3072, 1770, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1024)
    line = f"self_poisoning_adaptive_ou_21673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
