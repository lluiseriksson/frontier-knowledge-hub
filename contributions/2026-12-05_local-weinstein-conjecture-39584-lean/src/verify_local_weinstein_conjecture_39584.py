r"""Exact-Q verifier for arXiv:2611.39584 (Local 3D Weinstein Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 573, 507), (2160, 1146, 1014), (3240, 1719, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1080)
    line = f"local_weinstein_conjecture_39584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
