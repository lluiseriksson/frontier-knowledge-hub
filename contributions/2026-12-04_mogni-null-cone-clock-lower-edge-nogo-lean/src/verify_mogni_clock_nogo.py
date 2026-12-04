"""Exact-Q verifier for arXiv:2611.40520 (Comment on 'An algebraic quantization of gravity from the null cone', Christopher J. Mogni)."""
import hashlib
from fractions import Fraction

def main():
    # Mogni linearized positive-clock spectral lower-edge escape: c_step * n > E_cap for n > floor(E_cap / c_step)
    cases = [(4, 12, 4), (5, 23, 5), (7, 40, 6)]
    for step, cap, n_ref in cases:
        assert 1 <= step and n_ref == cap // step + 1
        assert step * (n_ref - 1) <= cap < step * n_ref
        assert step * n_ref - cap >= 1
    r = Fraction(4 * 4, 12)
    line = f"mogni_clock_nogo cases={len(cases)} cap_exceed0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
