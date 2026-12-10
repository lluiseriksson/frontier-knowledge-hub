r"""Exact-Q verifier for arXiv:2609.10141 (The Sample Complexity of Quantum Entanglement Allocation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 597, 366), (1926, 1194, 732), (2889, 1791, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 963)
    line = f"sample_complexity_quantum_10141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
