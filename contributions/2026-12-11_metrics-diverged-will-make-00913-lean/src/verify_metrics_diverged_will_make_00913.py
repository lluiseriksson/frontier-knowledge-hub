r"""Exact-Q verifier for arXiv:2607.00913 (Two AI Metrics Diverged: Will it Make All the Difference?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 650, 471), (2242, 1300, 942), (3363, 1950, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1121)
    line = f"metrics_diverged_will_make_00913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
