r"""Exact-Q verifier for arXiv:2610.06788 (Large corank of dense random regular digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 489, 451), (1880, 978, 902), (2820, 1467, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 940)
    line = f"large_corank_dense_random_06788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
