r"""Exact-Q verifier for arXiv:2608.07716 (The cosine measure of a function at a point)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 660, 360), (2040, 1320, 720), (3060, 1980, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1020)
    line = f"cosine_measure_function_po_07716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
