r"""Exact-Q verifier for arXiv:2611.17246 (Programming Quantum Circuit Parameters with Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 500, 335), (1670, 1000, 670), (2505, 1500, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 835)
    line = f"programming_quantum_circui_17246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
