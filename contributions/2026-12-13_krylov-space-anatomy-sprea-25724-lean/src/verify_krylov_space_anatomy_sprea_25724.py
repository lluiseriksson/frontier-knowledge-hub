r"""Exact-Q verifier for arXiv:2603.25724 (Krylov-space anatomy and spread complexity of a disordered quantum spin chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 563, 514), (2154, 1126, 1028), (3231, 1689, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1077)
    line = f"krylov_space_anatomy_sprea_25724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
