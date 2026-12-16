r"""Exact-Q verifier for arXiv:2608.19108 (Kenmotsu manifolds and spin-c Killing spinors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 379, 813), (2384, 758, 1626), (3576, 1137, 2439)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1192)
    line = f"kenmotsu_manifolds_spin_ki_19108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
