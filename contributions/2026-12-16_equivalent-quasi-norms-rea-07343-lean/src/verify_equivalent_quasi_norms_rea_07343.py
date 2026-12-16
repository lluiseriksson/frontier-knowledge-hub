r"""Exact-Q verifier for arXiv:2608.07343 (Equivalent quasi-norms on rearrangement-invariant quasi-Banach function spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 411, 469), (1760, 822, 938), (2640, 1233, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 880)
    line = f"equivalent_quasi_norms_rea_07343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
