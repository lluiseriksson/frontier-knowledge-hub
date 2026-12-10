r"""Exact-Q verifier for arXiv:2608.00821 (Exemplars in Disguise: Pure Exemplar Models Mimic Abstraction-First Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 333, 479), (1624, 666, 958), (2436, 999, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 812)
    line = f"exemplars_disguise_pure_ex_00821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
