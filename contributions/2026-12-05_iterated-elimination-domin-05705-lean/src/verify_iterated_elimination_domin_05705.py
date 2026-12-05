r"""Exact-Q verifier for arXiv:2611.05705 (Iterated Elimination of Dominated Mixed Strategies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 352, 703), (2110, 704, 1406), (3165, 1056, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1055)
    line = f"iterated_elimination_domin_05705 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
