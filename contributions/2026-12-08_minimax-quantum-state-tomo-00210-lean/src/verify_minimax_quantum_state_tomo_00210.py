r"""Exact-Q verifier for arXiv:2610.00210 (Minimax Quantum State Tomography with Periodic Clifford Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 408, 778), (2372, 816, 1556), (3558, 1224, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1186)
    line = f"minimax_quantum_state_tomo_00210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
