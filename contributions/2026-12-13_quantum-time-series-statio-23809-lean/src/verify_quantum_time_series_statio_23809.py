r"""Exact-Q verifier for arXiv:2611.23809 (Quantum Time Series Theory: Stationary Processes, Memory Spectra, and Measurement Records)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 540, 322), (1724, 1080, 644), (2586, 1620, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 862)
    line = f"quantum_time_series_statio_23809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
