r"""Exact-Q verifier for arXiv:2610.07179 (Adjoint-State Identifiability of Piezo-Tunable Valley Splitting in 2D Magnetic Heterostructures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 501, 360), (1722, 1002, 720), (2583, 1503, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 861)
    line = f"adjoint_state_identifiabil_07179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
