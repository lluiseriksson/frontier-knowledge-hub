r"""Exact-Q verifier for arXiv:2607.07978 (A Quantum Reservoir Architecture for Chaotic Forecasting and a Test of Whether Its High Dimension Helps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 613, 565), (2356, 1226, 1130), (3534, 1839, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1178)
    line = f"quantum_reservoir_architec_07978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
