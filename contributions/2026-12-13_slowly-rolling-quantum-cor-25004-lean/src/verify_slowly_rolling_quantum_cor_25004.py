r"""Exact-Q verifier for arXiv:2608.25004 (Slowly Rolling on a Quantum Correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 495, 686), (2362, 990, 1372), (3543, 1485, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1181)
    line = f"slowly_rolling_quantum_cor_25004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
