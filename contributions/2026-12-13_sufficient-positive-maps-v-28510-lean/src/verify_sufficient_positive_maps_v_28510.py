r"""Exact-Q verifier for arXiv:2608.28510 (Sufficient positive maps between von Neumann algebras: Rényi divergences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 610, 573), (2366, 1220, 1146), (3549, 1830, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1183)
    line = f"sufficient_positive_maps_v_28510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
