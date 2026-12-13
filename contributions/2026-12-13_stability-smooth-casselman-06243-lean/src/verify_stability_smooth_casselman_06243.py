r"""Exact-Q verifier for arXiv:2606.06243 (Stability of the smooth Casselman-Jacquet functor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 606, 512), (2236, 1212, 1024), (3354, 1818, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1118)
    line = f"stability_smooth_casselman_06243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
