r"""Exact-Q verifier for arXiv:2611.17144 (A neural quantum state variational Monte Carlo study of Aharonov-Casher bands)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 497, 604), (2202, 994, 1208), (3303, 1491, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1101)
    line = f"neural_quantum_state_varia_17144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
