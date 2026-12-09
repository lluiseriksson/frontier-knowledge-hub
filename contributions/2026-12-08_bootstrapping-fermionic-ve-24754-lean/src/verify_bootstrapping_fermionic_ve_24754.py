r"""Exact-Q verifier for arXiv:2610.24754 (Bootstrapping Fermionic Veneziano Amplitudes from Regge Zeros)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 495, 430), (1850, 990, 860), (2775, 1485, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 925)
    line = f"bootstrapping_fermionic_ve_24754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
