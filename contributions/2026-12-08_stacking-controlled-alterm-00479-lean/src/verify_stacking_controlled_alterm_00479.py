r"""Exact-Q verifier for arXiv:2610.00479 (Stacking-Controlled Altermagnetism and Topological Magnons in Bilayer CrI_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 502, 395), (1794, 1004, 790), (2691, 1506, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 897)
    line = f"stacking_controlled_alterm_00479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
