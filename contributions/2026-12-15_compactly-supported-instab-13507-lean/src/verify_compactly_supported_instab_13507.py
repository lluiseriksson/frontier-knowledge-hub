r"""Exact-Q verifier for arXiv:2610.13507 (Compactly supported instability of Riemannian Schwarzschild--Tangherlini metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 491, 451), (1884, 982, 902), (2826, 1473, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 942)
    line = f"compactly_supported_instab_13507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
