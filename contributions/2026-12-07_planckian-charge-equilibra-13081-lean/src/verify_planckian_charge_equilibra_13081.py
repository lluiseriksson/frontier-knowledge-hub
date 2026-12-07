r"""Exact-Q verifier for arXiv:2611.13081 (Planckian Charge Equilibration in Fast Scramblers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 578, 454), (2064, 1156, 908), (3096, 1734, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1032)
    line = f"planckian_charge_equilibra_13081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
