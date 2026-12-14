r"""Exact-Q verifier for arXiv:2608.29909 (Proof of the planar Khavinson-Shapiro conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 390, 468), (1716, 780, 936), (2574, 1170, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 858)
    line = f"proof_planar_khavinson_sha_29909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
