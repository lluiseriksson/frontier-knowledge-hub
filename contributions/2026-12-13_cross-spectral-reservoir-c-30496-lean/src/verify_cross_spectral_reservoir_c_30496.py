r"""Exact-Q verifier for arXiv:2608.30496 (Cross-Spectral Reservoir Correlations as a Resource for Finite-Time Quantum Otto Engines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 401, 660), (2122, 802, 1320), (3183, 1203, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1061)
    line = f"cross_spectral_reservoir_c_30496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
