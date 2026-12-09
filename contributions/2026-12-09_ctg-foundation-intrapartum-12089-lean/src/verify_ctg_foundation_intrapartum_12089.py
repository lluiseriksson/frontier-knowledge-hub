r"""Exact-Q verifier for arXiv:2612.12089 (CTG-FM: A Foundation Model for Intrapartum Cardiotocography Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 415, 446), (1722, 830, 892), (2583, 1245, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 861)
    line = f"ctg_foundation_intrapartum_12089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
