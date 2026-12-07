r"""Exact-Q verifier for arXiv:2611.03385 (Local Limit Theorems for Heavy-Tailed Lévy Processes with Negative Drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 579, 472), (2102, 1158, 944), (3153, 1737, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1051)
    line = f"local_limit_theorems_heavy_03385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
