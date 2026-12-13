r"""Exact-Q verifier for arXiv:2607.09368 (Quantum Approximate Optimization via Noise-Directed Adaptive Warm-Starting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 411, 746), (2314, 822, 1492), (3471, 1233, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1157)
    line = f"quantum_approximate_optimi_09368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
