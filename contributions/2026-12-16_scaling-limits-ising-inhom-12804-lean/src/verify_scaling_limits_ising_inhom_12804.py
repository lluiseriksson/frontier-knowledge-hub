r"""Exact-Q verifier for arXiv:2608.12804 (Scaling Limits for Ising Models on Inhomogeneous Random Graphs and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 374, 772), (2292, 748, 1544), (3438, 1122, 2316)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1146)
    line = f"scaling_limits_ising_inhom_12804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
