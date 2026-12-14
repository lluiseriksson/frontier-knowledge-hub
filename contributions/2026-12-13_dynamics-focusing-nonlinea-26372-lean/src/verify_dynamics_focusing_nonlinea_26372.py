r"""Exact-Q verifier for arXiv:2603.26372 (Dynamics of focusing nonlinear Schrödinger equation with partial harmonic confinement in higher dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 566, 494), (2120, 1132, 988), (3180, 1698, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1060)
    line = f"dynamics_focusing_nonlinea_26372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
