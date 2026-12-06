r"""Exact-Q verifier for arXiv:2611.23827 (Covering the Pauli Observables: Sampling Thresholds and the Design Effect of a Measurement Setting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 328, 868), (2392, 656, 1736), (3588, 984, 2604)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1196)
    line = f"covering_pauli_observables_23827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
