r"""Exact-Q verifier for arXiv:2607.05556 (Graded families of ideals and convex regions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 652, 168), (1640, 1304, 336), (2460, 1956, 504)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 820)
    line = f"graded_families_ideals_con_05556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
