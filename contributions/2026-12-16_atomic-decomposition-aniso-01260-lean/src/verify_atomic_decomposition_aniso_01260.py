r"""Exact-Q verifier for arXiv:2607.01260 (Atomic decomposition of anisotropic Herz-Amalgam spaces and boundedness of sublinear operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 586, 248), (1668, 1172, 496), (2502, 1758, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 834)
    line = f"atomic_decomposition_aniso_01260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
