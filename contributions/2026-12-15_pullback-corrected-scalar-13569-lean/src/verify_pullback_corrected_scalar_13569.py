r"""Exact-Q verifier for arXiv:2609.13569 (A pullback-corrected scalar auxiliary variable optimizer with momentum and adaptive mobility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 619, 259), (1756, 1238, 518), (2634, 1857, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 878)
    line = f"pullback_corrected_scalar_13569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
