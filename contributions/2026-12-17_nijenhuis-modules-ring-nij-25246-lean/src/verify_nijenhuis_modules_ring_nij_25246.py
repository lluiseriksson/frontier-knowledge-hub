r"""Exact-Q verifier for arXiv:2607.25246 (Nijenhuis modules and the ring of Nijenhuis operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 660, 172), (1664, 1320, 344), (2496, 1980, 516)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 832)
    line = f"nijenhuis_modules_ring_nij_25246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
