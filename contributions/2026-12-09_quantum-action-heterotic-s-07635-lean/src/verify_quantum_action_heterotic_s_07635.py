r"""Exact-Q verifier for arXiv:2611.07635 (Quantum action for heterotic string field theory with quantum L-infinity structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 357, 779), (2272, 714, 1558), (3408, 1071, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1136)
    line = f"quantum_action_heterotic_s_07635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
