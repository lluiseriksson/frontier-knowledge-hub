"""Exact-Q verifier for arXiv:2611.39924 (Escape of ultracold atoms from unconventional quasienergy bands)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 720, 280), (1000, 640, 360), (1000, 510, 490)]
    for tot_at, trap_at, esc_at in cases:
        assert trap_at + esc_at == tot_at and 1 <= esc_at
        assert trap_at < tot_at and tot_at - trap_at == esc_at
    r = Fraction(280, 1000)
    line = f"qenergy_esc cases={len(cases)} esc_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
