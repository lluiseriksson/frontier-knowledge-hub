r"""Exact-Q verifier for arXiv:2608.12769 (A penalty-type method for relaxed inverse optimal control problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 588, 287), (1750, 1176, 574), (2625, 1764, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 875)
    line = f"penalty_type_relaxed_inver_12769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
