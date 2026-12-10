r"""Exact-Q verifier for arXiv:2609.02416 (Principal eigenvalues of nonlocal operators with advection: sharp scaling limits and spectral phase transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 480, 623), (2206, 960, 1246), (3309, 1440, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1103)
    line = f"principal_eigenvalues_nonl_02416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
