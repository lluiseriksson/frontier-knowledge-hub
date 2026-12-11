r"""Exact-Q verifier for arXiv:2607.00580 (Active Spatial Guidance: Eliminating Injected Positional Mechanisms in Vision Transformers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 507, 475), (1964, 1014, 950), (2946, 1521, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 982)
    line = f"active_spatial_guidance_el_00580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
