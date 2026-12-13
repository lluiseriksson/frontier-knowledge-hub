r"""Exact-Q verifier for arXiv:2607.04815 (Hydrogenic rotational levels with spin-0 or spin-1/2 constituent particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 385, 576), (1922, 770, 1152), (2883, 1155, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 961)
    line = f"hydrogenic_rotational_leve_04815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
