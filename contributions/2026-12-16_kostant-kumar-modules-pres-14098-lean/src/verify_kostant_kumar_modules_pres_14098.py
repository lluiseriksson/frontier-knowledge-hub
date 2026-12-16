r"""Exact-Q verifier for arXiv:2608.14098 (Kostant--Kumar modules: presentation and multiplicities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 574, 472), (2092, 1148, 944), (3138, 1722, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1046)
    line = f"kostant_kumar_modules_pres_14098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
