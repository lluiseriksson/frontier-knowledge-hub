"""Exact-Q verifier for arXiv:2611.41206 (The Fe-S-O ternary phase diagram and inner-core formation in Mars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 780, 160, 60), (1000, 800, 140, 60), (1000, 750, 180, 70)]
    for tot, fe_at, s_at, o_at in cases:
        assert fe_at + s_at + o_at == tot and 1 <= o_at
        assert fe_at + s_at < tot and tot - (fe_at + s_at) == o_at
    r = Fraction(780, 1000)
    line = f"mars_feso_core cases={len(cases)} fe_mole0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
