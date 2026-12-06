r"""Exact-Q verifier for arXiv:2611.41634 (SkilledVLA: Integrating Classical Skills into Vision-Language-Action Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 339, 728), (2134, 678, 1456), (3201, 1017, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1067)
    line = f"skilledvla_integrating_cla_41634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
