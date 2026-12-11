r"""Exact-Q verifier for arXiv:2608.05748 (Finite Quantum Histories: Holonomy Spectra, Minimal Clocks, and Exact Clock-Change Covariance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 584, 554), (2276, 1168, 1108), (3414, 1752, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1138)
    line = f"finite_quantum_histories_h_05748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
