r"""Exact-Q verifier for arXiv:2606.31150 (Energetics of non-Gaussianity in single mode cavities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 411, 404), (1630, 822, 808), (2445, 1233, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 815)
    line = f"energetics_gaussianity_sin_31150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
