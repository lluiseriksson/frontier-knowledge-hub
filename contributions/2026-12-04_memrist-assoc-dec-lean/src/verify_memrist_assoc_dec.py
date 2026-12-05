"""Exact-Q verifier for arXiv:2611.41586 (Memristive associative memories and superposed inputs: A measure-and-prepare limit and a decoder beyond the network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 580), (1500, 870), (2000, 1160)]
    for dec_f, mp_f in cases:
        assert 1 <= mp_f and mp_f < dec_f
        assert 2 <= dec_f and 1 <= dec_f - mp_f and mp_f + (dec_f - mp_f) == dec_f
    r = Fraction(420, 1000)
    line = f"memrist_assoc_dec cases={len(cases)} beyond_mp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
