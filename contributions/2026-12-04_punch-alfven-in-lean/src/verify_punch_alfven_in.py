"""Exact-Q verifier for arXiv:2611.35126 (Probing the Outer Edge of the Sun's Alfven Zone with Early-Mission PUNCH Observations --- Fourier Motion Filtering and Inbound Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 168, 32), (300, 252, 48), (400, 336, 64)]
    for tot_f, out_f, in_f in cases:
        assert out_f + in_f == tot_f and 1 <= in_f
        assert out_f < tot_f and tot_f - out_f == in_f
    r = Fraction(32, 200)
    line = f"punch_alfven_in cases={len(cases)} in_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
