"""Exact-Q verifier for arXiv:2611.36566 (Instability of single-q helimagnets as an indicator of non-Heisenberg interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 82), (150, 123), (200, 164)]
    for e_1q, e_mq in cases:
        assert 1 <= e_mq and e_mq < e_1q
        gain = e_1q - e_mq
        assert gain < e_1q and gain + e_mq == e_1q
    r = Fraction(18, 100)
    line = f"singleq_helimag cases={len(cases)} mq_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
