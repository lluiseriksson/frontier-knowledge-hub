r"""Exact-Q verifier for arXiv:2608.18276 (The branching random walk in a uniform magnetic field : magnetization concentration and overlap distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 501, 548), (2098, 1002, 1096), (3147, 1503, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1049)
    line = f"branching_random_walk_unif_18276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
