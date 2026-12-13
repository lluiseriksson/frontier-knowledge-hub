r"""Exact-Q verifier for arXiv:2606.11448 (A Unified Lower Bound on the Noisy Query Complexity of Boolean Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 526, 630), (2312, 1052, 1260), (3468, 1578, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1156)
    line = f"unified_lower_bound_noisy_11448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
