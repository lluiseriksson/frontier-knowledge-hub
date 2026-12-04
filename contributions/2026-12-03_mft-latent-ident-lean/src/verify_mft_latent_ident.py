"""Exact-Q verifier for arXiv:2612.00398 (Moral Foundations Theory aggregate-score identifiability loss)."""
import hashlib

def main():
    # Polarized profile (9, 1) vs moderate profile (5, 5): identical sum 10, L1 divergence 8 > 0!
    h, l, m = 9, 1, 5
    assert h + l == 2 * m == 10
    div = abs(h - m) + abs(l - m)
    assert div == h - l == 8 > 0
    line = f"sum={h+l} polarized=({h},{l}) moderate=({m},{m}) l1_div={div}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
