"""Exact-Q verifier for arXiv:2612.01160 (Communicative convergence vs identity linguistic diversity)."""
import hashlib
from fractions import Fraction

def main():
    # Pure convergence update: u1' = (1-a)*u1 + a*u2, u2' = (1-a)*u2 + a*u1 -> |u1'-u2'| = (1-2a)|u1-u2|
    u1, u2, a = Fraction(1, 1), Fraction(0, 1), Fraction(1, 5)
    u1p = (1 - a) * u1 + a * u2
    u2p = (1 - a) * u2 + a * u1
    assert u1p - u2p == (1 - 2 * a) * (u1 - u2) == Fraction(3, 5) < u1 - u2
    line = f"d0={u1-u2} d1={u1p-u2p} contraction={1 - 2 * a}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
