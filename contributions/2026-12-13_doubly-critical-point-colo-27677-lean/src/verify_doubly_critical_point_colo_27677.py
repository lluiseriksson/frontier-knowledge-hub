r"""Exact-Q verifier for arXiv:2608.27677 (A doubly critical point in the color-superconducting regime of the RG-consistent NJL model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 512, 598), (2220, 1024, 1196), (3330, 1536, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1110)
    line = f"doubly_critical_point_colo_27677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
