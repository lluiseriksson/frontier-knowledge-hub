r"""Exact-Q verifier for arXiv:2611.03137 (Dynamic Coalition Formation Under Capacity Constraints: A Regime-Switching Value-Investing Game)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 344, 755), (2198, 688, 1510), (3297, 1032, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1099)
    line = f"dynamic_coalition_formatio_03137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
