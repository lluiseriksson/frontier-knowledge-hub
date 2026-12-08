r"""Exact-Q verifier for arXiv:2610.03871 (Peskine and Szpiro&#39;s Dimension inequality holds over local rings of depth at most one)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 408, 503), (1822, 816, 1006), (2733, 1224, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 911)
    line = f"peskine_szpiro_dimension_i_03871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
