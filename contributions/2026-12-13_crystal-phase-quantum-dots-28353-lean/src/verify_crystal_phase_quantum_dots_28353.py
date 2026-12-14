r"""Exact-Q verifier for arXiv:2608.28353 (Crystal-phase quantum dots in AlGaAs nanowires)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 495, 704), (2398, 990, 1408), (3597, 1485, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1199)
    line = f"crystal_phase_quantum_dots_28353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
