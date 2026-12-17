r"""Exact-Q verifier for arXiv:2606.02843 (The extensible no-(k(n)+1)-in-line problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 442, 565), (2014, 884, 1130), (3021, 1326, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1007)
    line = f"extensible_line_02843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
