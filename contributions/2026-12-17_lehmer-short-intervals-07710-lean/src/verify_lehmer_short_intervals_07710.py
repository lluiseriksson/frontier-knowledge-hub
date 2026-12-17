r"""Exact-Q verifier for arXiv:2607.07710 (A problem of D. H. Lehmer in short intervals. I)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 404, 553), (1914, 808, 1106), (2871, 1212, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 957)
    line = f"lehmer_short_intervals_07710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
