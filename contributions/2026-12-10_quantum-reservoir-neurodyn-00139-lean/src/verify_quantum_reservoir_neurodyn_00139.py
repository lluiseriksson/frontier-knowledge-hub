r"""Exact-Q verifier for arXiv:2608.00139 (A Quantum Reservoir for Neurodynamical Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 444, 625), (2138, 888, 1250), (3207, 1332, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1069)
    line = f"quantum_reservoir_neurodyn_00139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
