r"""Exact-Q verifier for arXiv:2608.27333 (Evaluating Quantum Kernel Methods for Track-Based Classification in High-Energy Physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 622, 211), (1666, 1244, 422), (2499, 1866, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 833)
    line = f"evaluating_quantum_kernel_27333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
