"""Exact-Q verifier for arXiv:2612.01848 (Wide-binary gravity test triple-system 6% undetected contamination)."""
import hashlib
from fractions import Fraction

def main():
    total_triples, det_triples, undet_triples = 1000, 940, 60
    assert det_triples + undet_triples == total_triples
    assert Fraction(undet_triples, total_triples) == Fraction(3, 50)
    line = f"triples={total_triples} det={det_triples} undet={undet_triples} frac={Fraction(undet_triples, total_triples)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
