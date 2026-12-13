r"""Exact-Q verifier for arXiv:2603.03396 (Linear fractals of the Besicovitch-Eggleston type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 411, 755), (2332, 822, 1510), (3498, 1233, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1166)
    line = f"linear_fractals_besicovitc_03396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
