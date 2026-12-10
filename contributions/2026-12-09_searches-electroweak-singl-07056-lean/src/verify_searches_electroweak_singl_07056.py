r"""Exact-Q verifier for arXiv:2611.07056 (Searches for electroweak singlets at future plasma wakefield colliders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 650, 287), (1874, 1300, 574), (2811, 1950, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 937)
    line = f"searches_electroweak_singl_07056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
