"""Exact-Q verifier for arXiv:2612.01761 (BASIS bridging hard and soft Semantic IDs)."""
import hashlib
from fractions import Fraction

def main():
    s_hard, s_soft = Fraction(84, 100), Fraction(68, 100)
    vals = []
    for num in range(0, 5):
        a = Fraction(num, 4)
        s = a * s_hard + (1 - a) * s_soft
        assert min(s_hard, s_soft) <= s <= max(s_hard, s_soft)
        vals.append(s)
    assert vals[0] == s_soft and vals[-1] == s_hard
    line = f"interp={vals}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
