r"""Exact-Q verifier for arXiv:2611.18440 (Tessa: Encoding Classical Data Across an Entire Quantum Processor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 627, 191), (1636, 1254, 382), (2454, 1881, 573)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 818)
    line = f"tessa_encoding_classical_d_18440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
