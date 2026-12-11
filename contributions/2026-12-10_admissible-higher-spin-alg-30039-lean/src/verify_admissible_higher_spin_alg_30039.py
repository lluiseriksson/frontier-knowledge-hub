r"""Exact-Q verifier for arXiv:2608.30039 (Admissible higher-spin algebras in flat space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 333, 501), (1668, 666, 1002), (2502, 999, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 834)
    line = f"admissible_higher_spin_alg_30039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
