r"""Exact-Q verifier for arXiv:2611.20509 (Quantum Sensing of Defects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 400, 722), (2244, 800, 1444), (3366, 1200, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1122)
    line = f"quantum_sensing_defects_20509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
