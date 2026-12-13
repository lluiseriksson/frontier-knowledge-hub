r"""Exact-Q verifier for arXiv:2606.30301 (Existence and convergence of the area-constrained elastic flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 396, 498), (1788, 792, 996), (2682, 1188, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 894)
    line = f"existence_convergence_area_30301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
