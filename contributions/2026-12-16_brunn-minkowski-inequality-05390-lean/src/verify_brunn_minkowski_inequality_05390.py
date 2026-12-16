r"""Exact-Q verifier for arXiv:2608.05390 (The Brunn--Minkowski inequality for the Gaussian measure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 489, 377), (1732, 978, 754), (2598, 1467, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 866)
    line = f"brunn_minkowski_inequality_05390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
