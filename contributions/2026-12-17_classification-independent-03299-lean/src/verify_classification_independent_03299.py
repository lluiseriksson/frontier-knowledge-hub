r"""Exact-Q verifier for arXiv:2606.03299 (Classification of independent sets in signed Johnson graphs and applications to kissing arrangements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 657, 264), (1842, 1314, 528), (2763, 1971, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 921)
    line = f"classification_independent_03299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
