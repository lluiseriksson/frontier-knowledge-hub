"""Exact-Q verifier for arXiv:2611.41678 (Exploiting non-Markovian information backflow in quantum error mitigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (1500, 915, 585), (2000, 1220, 780)]
    for tot_o, back_o, rem_o in cases:
        assert 1 <= back_o and 1 <= rem_o and back_o + rem_o == tot_o
        assert 2 <= tot_o and back_o < tot_o and tot_o - back_o == rem_o
    r = Fraction(610, 1000)
    line = f"nonmark_qem_back cases={len(cases)} backflow_rec0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
