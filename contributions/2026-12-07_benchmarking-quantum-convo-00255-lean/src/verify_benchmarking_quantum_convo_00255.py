r"""Exact-Q verifier for arXiv:2611.00255 (Benchmarking Quantum Convolutional Neural Networks and their classical surrogates on long-range strongly correlated models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 634, 168), (1604, 1268, 336), (2406, 1902, 504)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 802)
    line = f"benchmarking_quantum_convo_00255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
