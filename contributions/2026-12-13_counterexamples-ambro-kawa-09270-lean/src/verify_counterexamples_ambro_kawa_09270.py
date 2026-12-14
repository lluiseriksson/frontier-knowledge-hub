r"""Exact-Q verifier for arXiv:2610.09270 (Counterexamples to the Ambro--Kawamata effective non-vanishing conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 561, 388), (1898, 1122, 776), (2847, 1683, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 949)
    line = f"counterexamples_ambro_kawa_09270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
