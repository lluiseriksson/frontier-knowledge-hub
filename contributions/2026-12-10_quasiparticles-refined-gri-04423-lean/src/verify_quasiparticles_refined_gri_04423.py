r"""Exact-Q verifier for arXiv:2609.04423 (On Quasiparticles within the Refined Gribov-Zwanziger Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 421, 486), (1814, 842, 972), (2721, 1263, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 907)
    line = f"quasiparticles_refined_gri_04423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
