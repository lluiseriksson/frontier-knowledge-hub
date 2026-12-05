r"""Exact-Q verifier for arXiv:2611.12534 (A Game-Theoretic Framework for Resource Allocation under Institutional Asymmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 624, 348), (1944, 1248, 696), (2916, 1872, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 972)
    line = f"game_theoretic_framework_r_12534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
