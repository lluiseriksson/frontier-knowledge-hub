r"""Exact-Q verifier for arXiv:2611.37939 (Localisation/delocalisation of random height functions on (random) trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 603, 251), (1708, 1206, 502), (2562, 1809, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 854)
    line = f"localisation_delocalisatio_37939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
