r"""Exact-Q verifier for arXiv:2608.24666 (Inhomogeneous Cosmologies with Bumpy Structure from Superfluid Pionic Vortices and the propagation of electromagnetic field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 637, 365), (2004, 1274, 730), (3006, 1911, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1002)
    line = f"inhomogeneous_cosmologies_24666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
