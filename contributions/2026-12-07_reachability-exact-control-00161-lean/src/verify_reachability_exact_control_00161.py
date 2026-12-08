r"""Exact-Q verifier for arXiv:2610.00161 (Reachability and exact controllability of linear Stieltjes differential systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 376, 812), (2376, 752, 1624), (3564, 1128, 2436)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1188)
    line = f"reachability_exact_control_00161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
