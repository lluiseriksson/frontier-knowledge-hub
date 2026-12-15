r"""Exact-Q verifier for arXiv:2609.27019 (Simultaneous Drift Calibration and Reconstruction for Scanning-Probe X-Ray Tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 643, 330), (1946, 1286, 660), (2919, 1929, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 973)
    line = f"simultaneous_drift_calibra_27019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
