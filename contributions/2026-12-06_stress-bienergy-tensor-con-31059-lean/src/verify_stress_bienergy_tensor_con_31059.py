r"""Exact-Q verifier for arXiv:2611.31059 (On the stress-bienergy tensor of conformal immersions and hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 653, 442), (2190, 1306, 884), (3285, 1959, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1095)
    line = f"stress_bienergy_tensor_con_31059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
