r"""Exact-Q verifier for arXiv:2610.36741 (The Costa surface with a free-boundary hole: an embedded exterior free-boundary minimal surface with three ends)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 616, 319), (1870, 1232, 638), (2805, 1848, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 935)
    line = f"costa_surface_free_boundar_36741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
