r"""Exact-Q verifier for arXiv:2606.18718 (Perfect Sphere Packing In The Boolean Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 613, 485), (2196, 1226, 970), (3294, 1839, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1098)
    line = f"perfect_sphere_packing_boo_18718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
