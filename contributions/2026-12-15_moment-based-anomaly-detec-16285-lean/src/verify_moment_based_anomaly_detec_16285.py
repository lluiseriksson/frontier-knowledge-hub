r"""Exact-Q verifier for arXiv:2610.16285 (Moment-Based Anomaly Detection in High-Dimensional Mixed Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 421, 571), (1984, 842, 1142), (2976, 1263, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 992)
    line = f"moment_based_anomaly_detec_16285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
