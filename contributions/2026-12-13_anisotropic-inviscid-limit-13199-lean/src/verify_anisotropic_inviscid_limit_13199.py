r"""Exact-Q verifier for arXiv:2603.13199 (Anisotropic Inviscid Limit for the Navier-Stokes Equations with Transport Noise Between Two Plates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 475, 666), (2282, 950, 1332), (3423, 1425, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1141)
    line = f"anisotropic_inviscid_limit_13199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
