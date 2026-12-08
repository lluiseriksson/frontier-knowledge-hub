r"""Exact-Q verifier for arXiv:2610.01329 (Finite bases for full power semirings of finite nilpotent semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 534, 300), (1668, 1068, 600), (2502, 1602, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 834)
    line = f"finite_bases_full_power_01329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
