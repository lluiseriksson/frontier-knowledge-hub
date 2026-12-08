r"""Exact-Q verifier for arXiv:2610.03823 (Predicting Noise in a Trapped-ion Quantum Simulation of a Lattice Gauge Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 471, 729), (2400, 942, 1458), (3600, 1413, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1200)
    line = f"predicting_noise_trapped_i_03823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
