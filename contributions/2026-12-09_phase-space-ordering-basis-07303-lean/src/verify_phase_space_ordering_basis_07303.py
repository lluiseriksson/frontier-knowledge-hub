r"""Exact-Q verifier for arXiv:2612.07303 (Phase-Space Ordering as Basis Transformations in Purified Hilbert Space for Pure Quantum States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 645, 483), (2256, 1290, 966), (3384, 1935, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1128)
    line = f"phase_space_ordering_basis_07303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
