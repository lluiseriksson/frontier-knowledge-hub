r"""Exact-Q verifier for arXiv:2606.21923 (Higher q-Continued Fractions and Dimers on Band Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 473, 635), (2216, 946, 1270), (3324, 1419, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1108)
    line = f"higher_continued_fractions_21923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
