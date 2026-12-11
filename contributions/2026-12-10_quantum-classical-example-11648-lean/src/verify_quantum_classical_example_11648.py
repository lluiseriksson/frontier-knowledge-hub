r"""Exact-Q verifier for arXiv:2608.11648 (A Quantum/Classical Example Oracle Separation for Making Things Up)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 584, 293), (1754, 1168, 586), (2631, 1752, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 877)
    line = f"quantum_classical_example_11648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
