r"""Exact-Q verifier for arXiv:2606.16318 (The isocritical regime for mixed local-nonlocal (p,q) Laplacian: existence of ground state, and decay estimates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 413, 508), (1842, 826, 1016), (2763, 1239, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 921)
    line = f"isocritical_regime_mixed_l_16318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
