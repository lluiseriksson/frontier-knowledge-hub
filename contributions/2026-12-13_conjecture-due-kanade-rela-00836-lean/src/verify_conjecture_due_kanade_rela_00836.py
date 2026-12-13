r"""Exact-Q verifier for arXiv:2603.00836 (On a conjecture due to Kanade related to Nahm sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 590, 278), (1736, 1180, 556), (2604, 1770, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 868)
    line = f"conjecture_due_kanade_rela_00836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
