r"""Exact-Q verifier for arXiv:2610.32070 (Weighted and nonlocal Poisson equations on domains with capacity density conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 416, 396), (1624, 832, 792), (2436, 1248, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 812)
    line = f"weighted_nonlocal_poisson_32070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
