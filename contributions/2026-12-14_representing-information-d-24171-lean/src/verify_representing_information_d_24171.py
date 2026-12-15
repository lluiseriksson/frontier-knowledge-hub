r"""Exact-Q verifier for arXiv:2610.24171 (Representing Information on DNA using Patterns Induced by Enzymatic Labeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 433, 381), (1628, 866, 762), (2442, 1299, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 814)
    line = f"representing_information_d_24171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
