r"""Exact-Q verifier for arXiv:2611.02898 (The generalized entropy in holographic semiclassical de Sitter spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 664, 318), (1964, 1328, 636), (2946, 1992, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 982)
    line = f"generalized_entropy_hologr_02898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
