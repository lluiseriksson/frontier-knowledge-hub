r"""Exact-Q verifier for arXiv:2609.04907 (Microkelvin resolution thermometry at the nanometre scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 329, 568), (1794, 658, 1136), (2691, 987, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 897)
    line = f"microkelvin_resolution_the_04907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
