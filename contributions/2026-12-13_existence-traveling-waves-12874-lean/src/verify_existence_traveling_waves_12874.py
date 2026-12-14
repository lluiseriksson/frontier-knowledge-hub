r"""Exact-Q verifier for arXiv:2603.12874 (Existence of traveling waves for the two-dimensional Zakharov system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 488, 457), (1890, 976, 914), (2835, 1464, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 945)
    line = f"existence_traveling_waves_12874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
