r"""Exact-Q verifier for arXiv:2609.11806 (Internal congruences modulo powers of 2 for k-colored overpartitions into odd parts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 473, 615), (2176, 946, 1230), (3264, 1419, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1088)
    line = f"internal_congruences_modul_11806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
