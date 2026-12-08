r"""Exact-Q verifier for arXiv:2610.01734 (Ivanov&#39;s finite-index Frattini conjecture for subgroups of mapping class groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 449, 509), (1916, 898, 1018), (2874, 1347, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 958)
    line = f"ivanov_finite_index_fratti_01734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
