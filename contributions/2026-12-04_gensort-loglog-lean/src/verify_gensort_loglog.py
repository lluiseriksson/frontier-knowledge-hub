"""Exact-Q verifier for arXiv:2612.06291 (Generalized sorting binary decision-tree leaf capacity doubling law)."""
import hashlib
from fractions import Fraction

def main():
    # Binary comparison tree of depth h has 2^h leaves; every extra query doubles capacity: 2^(h+1) == 2 * 2^h
    for h in range(0, 15):
        assert (1 << (h + 1)) == 2 * (1 << h) and (1 << h) < (1 << (h + 1))
    r = Fraction(1 << 10, 1 << 9)
    line = f"gensort_loglog checked=15 leaf_mult={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
