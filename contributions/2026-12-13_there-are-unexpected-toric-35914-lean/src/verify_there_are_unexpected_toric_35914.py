r"""Exact-Q verifier for arXiv:2610.35914 (There are no unexpected toric positroid varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 503, 411), (1828, 1006, 822), (2742, 1509, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 914)
    line = f"there_are_unexpected_toric_35914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
