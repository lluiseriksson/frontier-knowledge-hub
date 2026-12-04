"""Exact-Q verifier for arXiv:2612.01058 (Clinical flow cytometry cross-panel marker overlap)."""
import hashlib
from fractions import Fraction

def main():
    m1, m2, shared = 18, 22, 11
    union_sz = m1 + m2 - shared
    unshared = (m1 - shared) + (m2 - shared)
    assert shared + unshared == union_sz == 29
    jaccard = Fraction(shared, union_sz)
    assert jaccard == Fraction(11, 29) < 1
    line = f"m1={m1} m2={m2} shared={shared} union={union_sz} jaccard={jaccard}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
