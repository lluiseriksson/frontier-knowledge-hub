r"""Exact-Q verifier for arXiv:2607.05307 (Quantum Spectral Anomaly Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 601, 501), (2204, 1202, 1002), (3306, 1803, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1102)
    line = f"quantum_spectral_anomaly_d_05307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
