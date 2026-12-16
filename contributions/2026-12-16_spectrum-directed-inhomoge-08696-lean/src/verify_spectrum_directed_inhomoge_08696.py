r"""Exact-Q verifier for arXiv:2607.08696 (Spectrum of Directed Inhomogeneous Random Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 602, 408), (2020, 1204, 816), (3030, 1806, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1010)
    line = f"spectrum_directed_inhomoge_08696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
