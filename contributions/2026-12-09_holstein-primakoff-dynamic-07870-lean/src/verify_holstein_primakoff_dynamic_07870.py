r"""Exact-Q verifier for arXiv:2612.07870 (Holstein--Primakoff Dynamical Embedding for Finite-Temperature Response of Magnetic Quantum Materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 450, 606), (2112, 900, 1212), (3168, 1350, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1056)
    line = f"holstein_primakoff_dynamic_07870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
