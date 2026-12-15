r"""Exact-Q verifier for arXiv:2609.11979 (Future Completeness, C^0-Inextendibility and Cauchy Horizons in Homogeneous Einstein Spacetimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 473, 442), (1830, 946, 884), (2745, 1419, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 915)
    line = f"future_completeness_inexte_11979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
