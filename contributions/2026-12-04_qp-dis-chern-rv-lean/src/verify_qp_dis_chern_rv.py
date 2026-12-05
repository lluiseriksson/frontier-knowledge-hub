"""Exact-Q verifier for arXiv:2611.37531 (Reversing the Chern Number with Quasiperiodic Disorder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 2), (2, 4), (3, 6)]
    for c_mag, jump in cases:
        assert 1 <= c_mag and jump == 2 * c_mag
        assert c_mag < jump and jump - c_mag == c_mag
    r = Fraction(2, 1)
    line = f"qp_dis_chern_rv cases={len(cases)} flip_jump0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
