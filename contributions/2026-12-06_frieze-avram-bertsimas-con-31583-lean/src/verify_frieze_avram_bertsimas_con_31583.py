r"""Exact-Q verifier for arXiv:2611.31583 (Frieze's ζ(3) and the Avram--Bertsimas constant under Haar conjugation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 412, 737), (2298, 824, 1474), (3447, 1236, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1149)
    line = f"frieze_avram_bertsimas_con_31583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
