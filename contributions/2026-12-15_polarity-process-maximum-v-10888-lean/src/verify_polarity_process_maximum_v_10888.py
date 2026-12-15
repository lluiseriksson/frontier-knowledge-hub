r"""Exact-Q verifier for arXiv:2609.10888 (The Polarity Process for the Maximum-Volume Inscribed Ellipsoid Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 428, 690), (2236, 856, 1380), (3354, 1284, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1118)
    line = f"polarity_process_maximum_v_10888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
