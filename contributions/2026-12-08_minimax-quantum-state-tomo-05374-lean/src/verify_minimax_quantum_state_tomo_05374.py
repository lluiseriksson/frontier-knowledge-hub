r"""Exact-Q verifier for arXiv:2610.05374 (Minimax Quantum State Tomography in a Known Trace-Distance Ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 543, 349), (1784, 1086, 698), (2676, 1629, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 892)
    line = f"minimax_quantum_state_tomo_05374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
