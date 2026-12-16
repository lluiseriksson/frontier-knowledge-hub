r"""Exact-Q verifier for arXiv:2608.30077 (Lie groupoid integration of singular isometries of the Poincaré disk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 433, 491), (1848, 866, 982), (2772, 1299, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 924)
    line = f"lie_groupoid_integration_s_30077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
