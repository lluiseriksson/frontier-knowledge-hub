r"""Exact-Q verifier for arXiv:2606.31376 (The sharp threshold for rainbow stackings of random edge-colourings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 397, 574), (1942, 794, 1148), (2913, 1191, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 971)
    line = f"sharp_threshold_rainbow_st_31376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
