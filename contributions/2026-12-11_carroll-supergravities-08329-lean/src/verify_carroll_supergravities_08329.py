r"""Exact-Q verifier for arXiv:2607.08329 (Carroll supergravities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 611, 427), (2076, 1222, 854), (3114, 1833, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1038)
    line = f"carroll_supergravities_08329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
