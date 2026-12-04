"""Exact-Q verifier for arXiv:2612.04177 (JeVLM System 1.5 adaptive compute routing)."""
import hashlib
from fractions import Fraction

def main():
    c1, c2 = 10, 120
    a, d = 7, 10  # 70% System 1, 30% System 2
    avg = Fraction(a * c1 + (d - a) * c2, d)
    assert c1 <= avg <= c2
    assert avg == Fraction(43, 1)
    line = f"c1={c1} c2={c2} sys15_avg={avg} speedup={Fraction(c2, avg)}x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
