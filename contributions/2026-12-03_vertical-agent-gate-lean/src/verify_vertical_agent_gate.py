"""Exact-Q verifier for arXiv:2612.02555 (Vertical enterprise agent validator retry amplification)."""
import hashlib
from fractions import Fraction

def main():
    p = Fraction(7, 10)  # single-shot valid artifact prob
    q = 1 - p
    lines = []
    prev = Fraction(1, 1)
    for k in [1, 2, 3, 4]:
        fail_k = q ** k
        assert fail_k < prev
        prev = fail_k
        lines.append(f"k={k}: succ={1 - fail_k}")
    payload = "|".join(lines)
    print(payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
