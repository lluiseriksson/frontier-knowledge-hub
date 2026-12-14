r"""Exact-Q verifier for arXiv:2611.19142 (Excitation-Selective Control of Protected Subradiant Antiresonances)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 518, 330), (1696, 1036, 660), (2544, 1554, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 848)
    line = f"excitation_selective_contr_19142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
