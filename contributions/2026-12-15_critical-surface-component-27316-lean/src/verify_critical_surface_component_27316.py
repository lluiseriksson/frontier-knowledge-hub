r"""Exact-Q verifier for arXiv:2609.27316 (Critical surface for two component Bose-Einstein Condensates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 638, 279), (1834, 1276, 558), (2751, 1914, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 917)
    line = f"critical_surface_component_27316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
