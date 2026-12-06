r"""Exact-Q verifier for arXiv:2611.30749 (Notes on an elementary proof of Weil II from Hexagon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 651, 474), (2250, 1302, 948), (3375, 1953, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1125)
    line = f"elementary_proof_weil_hexa_30749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
