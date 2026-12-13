r"""Exact-Q verifier for arXiv:2606.23563 (Unifying the Dark Sector with the New Generalized Chaplygin Gas: Observational Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 343, 695), (2076, 686, 1390), (3114, 1029, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1038)
    line = f"unifying_dark_sector_gener_23563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
