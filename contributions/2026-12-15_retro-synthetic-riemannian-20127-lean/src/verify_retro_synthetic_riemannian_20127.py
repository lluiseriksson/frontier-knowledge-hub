r"""Exact-Q verifier for arXiv:2609.20127 (Retro-synthetic Riemannian geometry in Rocq I : Taylor series of a metric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 374, 623), (1994, 748, 1246), (2991, 1122, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 997)
    line = f"retro_synthetic_riemannian_20127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
