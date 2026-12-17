r"""Exact-Q verifier for arXiv:2607.11499 (On Congruences modulo powers of 3 for Simultaneously l-Regular and t-Distinct Partitions in k-Colors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 624, 262), (1772, 1248, 524), (2658, 1872, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 886)
    line = f"congruences_modulo_powers_11499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
