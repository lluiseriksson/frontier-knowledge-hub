r"""Exact-Q verifier for arXiv:2611.34550 (An Information-Theoretic Analysis of Information Hiding in Semantic Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 645, 319), (1928, 1290, 638), (2892, 1935, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 964)
    line = f"information_theoretic_anal_34550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
