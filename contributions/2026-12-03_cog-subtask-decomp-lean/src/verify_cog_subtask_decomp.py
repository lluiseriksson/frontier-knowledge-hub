"""Exact-Q verifier for arXiv:2612.04336 (Bounded-rationality subtask planning search reduction)."""
import hashlib
from fractions import Fraction

def main():
    b, k = 4, 3
    flat_search = b ** (2 * k)
    subtask_search = 2 * (b ** k)
    assert subtask_search < flat_search
    speedup = Fraction(flat_search, subtask_search)
    assert speedup == Fraction(32, 1)
    line = f"b={b} k={k} flat={flat_search} subtask={subtask_search} speedup={speedup}x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
