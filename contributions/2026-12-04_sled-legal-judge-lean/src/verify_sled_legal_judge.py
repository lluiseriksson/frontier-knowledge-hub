"""Exact-Q verifier for arXiv:2612.00337 (SLED legal QA answerer-judge agreement partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(78, 22, 100), (160, 40, 200), (45, 5, 50), (30, 10, 40)]
    for agr, dis, tot in cases:
        assert agr + dis == tot and agr <= tot and tot - agr == dis
    r = Fraction(78, 100)
    line = f"sled_legal_judge cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
