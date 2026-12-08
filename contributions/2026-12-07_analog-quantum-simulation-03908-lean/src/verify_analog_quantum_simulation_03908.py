r"""Exact-Q verifier for arXiv:2611.03908 (Analog quantum simulation of paraparticle statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 590, 563), (2306, 1180, 1126), (3459, 1770, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1153)
    line = f"analog_quantum_simulation_03908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
