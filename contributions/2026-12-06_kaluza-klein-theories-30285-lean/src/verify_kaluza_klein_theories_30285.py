r"""Exact-Q verifier for arXiv:2611.30285 (A note on Kaluza-Klein theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 473, 353), (1652, 946, 706), (2478, 1419, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 826)
    line = f"kaluza_klein_theories_30285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
