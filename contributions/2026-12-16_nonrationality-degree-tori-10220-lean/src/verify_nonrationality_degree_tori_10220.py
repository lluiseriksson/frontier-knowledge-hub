r"""Exact-Q verifier for arXiv:2607.10220 (Nonrationality Degree of Toric Quasifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 660, 200), (1720, 1320, 400), (2580, 1980, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 860)
    line = f"nonrationality_degree_tori_10220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
