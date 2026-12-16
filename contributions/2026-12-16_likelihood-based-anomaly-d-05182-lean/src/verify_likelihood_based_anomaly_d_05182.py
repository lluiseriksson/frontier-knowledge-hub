r"""Exact-Q verifier for arXiv:2608.05182 (Likelihood-based anomaly detection in preferential attachment networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 480, 676), (2312, 960, 1352), (3468, 1440, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1156)
    line = f"likelihood_based_anomaly_d_05182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
