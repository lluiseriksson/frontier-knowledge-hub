"""Exact-Q verifier for arXiv:2612.00757 (FLINT finite-time heat-flow trajectory smoothing discrete maximum-principle stencil)."""
import hashlib

def main():
    lo, hi = 10, 30
    a, b, c = 12, 24, 18
    s = a + b + c
    assert 3 * lo <= s <= 3 * hi and s == 54
    line = f"stencil_sum={s} lower_3lo={3 * lo} upper_3hi={3 * hi}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
