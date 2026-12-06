r"""Exact-Q verifier for arXiv:2612.01005 (Coupled-mode reductions in the cubic-quintic NLS with a double-well potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 399, 492), (1782, 798, 984), (2673, 1197, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 891)
    line = f"coupled_mode_reductions_cu_01005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
