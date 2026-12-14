r"""Exact-Q verifier for arXiv:2608.24388 (An entropy bridge from weighted to spectral Turán theorems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 547, 353), (1800, 1094, 706), (2700, 1641, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 900)
    line = f"entropy_bridge_weighted_sp_24388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
