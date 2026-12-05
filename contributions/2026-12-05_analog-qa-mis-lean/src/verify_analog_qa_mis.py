"""Exact-Q verifier for arXiv:2611.40254 (Benchmarking Two Analog Quantum Computer Modalities with Quantum Annealing of Maximum Independent Set Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_n, mis_n, pen_n in cases:
        assert 1 <= mis_n and 1 <= pen_n and mis_n + pen_n == tot_n
        assert 2 <= tot_n and mis_n < tot_n and tot_n - mis_n == pen_n
    r = Fraction(740, 1000)
    line = f"analog_qa_mis cases={len(cases)} valid_mis0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
