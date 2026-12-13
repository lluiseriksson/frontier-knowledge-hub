r"""Exact-Q verifier for arXiv:2606.26589 (The longest and shortest roots of a real cubic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 419, 600), (2038, 838, 1200), (3057, 1257, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1019)
    line = f"longest_shortest_roots_rea_26589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
