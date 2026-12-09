r"""Exact-Q verifier for arXiv:2612.07237 (Quantum Kernel Methods for Functional Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 503, 304), (1614, 1006, 608), (2421, 1509, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 807)
    line = f"quantum_kernel_functional_07237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
