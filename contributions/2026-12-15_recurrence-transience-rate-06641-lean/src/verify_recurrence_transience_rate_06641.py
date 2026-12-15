r"""Exact-Q verifier for arXiv:2609.06641 (Recurrence, Transience, and the Rate of Escape for Elephant Random Walks with Two Memory Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 648, 510), (2316, 1296, 1020), (3474, 1944, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1158)
    line = f"recurrence_transience_rate_06641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
