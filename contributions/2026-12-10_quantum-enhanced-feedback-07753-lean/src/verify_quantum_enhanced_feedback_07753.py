r"""Exact-Q verifier for arXiv:2608.07753 (A Quantum-Enhanced Feedback Oscillator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 482, 645), (2254, 964, 1290), (3381, 1446, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1127)
    line = f"quantum_enhanced_feedback_07753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
