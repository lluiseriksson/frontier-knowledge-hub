"""Exact-Q verifier for arXiv:2612.06111 (StyleWarp periodic gait phase-wrapping modular invariance)."""
import hashlib
from fractions import Fraction

def main():
    # Advancing gait phase phi by k full stride periods P leaves modular phase (phi + k*P) % P == phi % P invariant!
    cases = [(35, 100, 4), (72, 360, 7), (15, 60, 12)]
    for phi, P, k in cases:
        assert (phi + k * P) % P == phi % P and phi % P < P
    r = Fraction(35 % 100, 100)
    line = f"stylewarp_gait cases={len(cases)} phase0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
