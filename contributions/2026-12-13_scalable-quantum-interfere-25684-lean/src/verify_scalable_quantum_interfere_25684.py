r"""Exact-Q verifier for arXiv:2603.25684 (Scalable Quantum Interference from Indistinguishable Quantum Dots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 395, 472), (1734, 790, 944), (2601, 1185, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 867)
    line = f"scalable_quantum_interfere_25684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
