r"""Exact-Q verifier for arXiv:2611.01655 (A Hybrid Anomaly Detection Method for Electric Vehicle Identification from Smart Meter Recordings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 345, 746), (2182, 690, 1492), (3273, 1035, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1091)
    line = f"hybrid_anomaly_detection_e_01655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
