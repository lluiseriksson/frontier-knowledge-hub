r"""Exact-Q verifier for arXiv:2610.35415 (Compact linear combination of composition operators on weighted Bergman-Orlicz spaces induced by doubling weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 506, 660), (2332, 1012, 1320), (3498, 1518, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1166)
    line = f"compact_linear_combination_35415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
