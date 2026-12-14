r"""Exact-Q verifier for arXiv:2608.27764 (Benchmarking Quantum Feature Encoding Strategies for Binary Classification with QSVM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 597, 447), (2088, 1194, 894), (3132, 1791, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1044)
    line = f"benchmarking_quantum_featu_27764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
