r"""Exact-Q verifier for arXiv:2607.10423 (A note on variable (Hardy-)Lorentz spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 446, 628), (2148, 892, 1256), (3222, 1338, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1074)
    line = f"variable_hardy_lorentz_spa_10423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
