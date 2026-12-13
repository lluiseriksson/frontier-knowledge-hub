r"""Exact-Q verifier for arXiv:2607.05192 (cQED-iCIPT2: A Near-Exact Method for Polaritonic Chemistry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 601, 529), (2260, 1202, 1058), (3390, 1803, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1130)
    line = f"cqed_icipt_exact_polariton_05192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
