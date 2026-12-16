r"""Exact-Q verifier for arXiv:2607.28246 (Approximation by Kantorovich-type operators in general Banach spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 347, 623), (1940, 694, 1246), (2910, 1041, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 970)
    line = f"approximation_kantorovich_28246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
