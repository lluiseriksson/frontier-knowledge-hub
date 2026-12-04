"""Exact-Q verifier for arXiv:2612.01804 (TTS speaker diarization DER additive decomposition)."""
import hashlib
from fractions import Fraction

def main():
    fa, miss, conf, speech = 18, 27, 15, 600
    der = Fraction(fa + miss + conf, speech)
    assert der == Fraction(1, 10)
    assert der == Fraction(fa, speech) + Fraction(miss, speech) + Fraction(conf, speech)
    line = f"FA={fa} Miss={miss} Conf={conf} DER={der}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
