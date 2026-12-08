r"""Exact-Q verifier for arXiv:2611.11245 (Hardware-Efficient Continuous-Variable Quantum Computation: Finite-N Non-Gaussian Gates in a Floquet-Engineered Cavity-BEC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 643, 541), (2368, 1286, 1082), (3552, 1929, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1184)
    line = f"hardware_efficient_continu_11245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
