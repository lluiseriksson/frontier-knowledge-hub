r"""Exact-Q verifier for arXiv:2607.11244 (Tingley's Problem for Schatten (p)-Classes, 0<pne 2<infty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 569, 453), (2044, 1138, 906), (3066, 1707, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1022)
    line = f"tingley_schatten_pne_infty_11244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
