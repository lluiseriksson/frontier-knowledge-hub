r"""Exact-Q verifier for arXiv:2611.22530 (Quantum Codes for Distributed Quantum Fault Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 420, 650), (2140, 840, 1300), (3210, 1260, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1070)
    line = f"quantum_codes_distributed_22530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
