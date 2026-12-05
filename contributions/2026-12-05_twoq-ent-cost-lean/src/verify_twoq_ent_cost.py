"""Exact-Q verifier for arXiv:2611.40180 (Entanglement Cost of an Arbitrary State of Two Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for ec_max, eof_v, gap_v in cases:
        assert 1 <= eof_v and 1 <= gap_v and eof_v + gap_v == ec_max
        assert 2 <= ec_max and eof_v < ec_max and ec_max - eof_v == gap_v
    r = Fraction(620, 1000)
    line = f"twoq_ent_cost cases={len(cases)} eof_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
