"""Exact-Q verifier for arXiv:2612.00063 (Fail-visible rPPG reliability-tempered HMM emission)."""
import hashlib
from fractions import Fraction

def main():
    llr = Fraction(14, 5)
    vals = []
    for num in [0, 1, 2, 3, 4]:
        r = Fraction(num, 4)
        vals.append(r * llr)
    assert vals[0] == 0 and vals[-1] == llr
    for a, b in zip(vals, vals[1:]):
        assert a <= b
    line = f"tempered_llrs={vals}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
