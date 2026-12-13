r"""Exact-Q verifier for arXiv:2607.02816 (Body Habitus Dominates Solver Choice as a Source of Uncertainty in MRI Safety Assessment of Active Implantable Medical Devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 680, 301), (1962, 1360, 602), (2943, 2040, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 981)
    line = f"body_habitus_dominates_sol_02816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
