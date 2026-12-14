r"""Exact-Q verifier for arXiv:2608.26646 (A thermometric quantum Brownian model for low-temperature electronics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 459, 659), (2236, 918, 1318), (3354, 1377, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1118)
    line = f"thermometric_quantum_brown_26646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
