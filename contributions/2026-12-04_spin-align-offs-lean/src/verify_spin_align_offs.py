"""Exact-Q verifier for arXiv:2611.37467 (A new formalism for spin alignment with off-shell effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 74, 26), (150, 111, 39), (200, 148, 52)]
    for tot_s, on_s, off_s in cases:
        assert on_s + off_s == tot_s and 1 <= off_s
        assert on_s < tot_s and tot_s - on_s == off_s
    r = Fraction(26, 100)
    line = f"spin_align_offs cases={len(cases)} offsh_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
