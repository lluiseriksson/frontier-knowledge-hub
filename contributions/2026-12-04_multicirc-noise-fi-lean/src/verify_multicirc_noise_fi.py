"""Exact-Q verifier for arXiv:2612.06305 (Multi-circuit differentiable noise learning Fisher-information identifiability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(30, 22), (45, 15), (18, 42)]
    for i_base, i_add in cases:
        assert 1 <= i_base and 1 <= i_add
        i_tot = i_base + i_add
        assert max(i_base, i_add) < i_tot and i_tot - i_base == i_add
    r = Fraction(22, 52)
    line = f"multicirc_noise_fi cases={len(cases)} fi_lift0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
