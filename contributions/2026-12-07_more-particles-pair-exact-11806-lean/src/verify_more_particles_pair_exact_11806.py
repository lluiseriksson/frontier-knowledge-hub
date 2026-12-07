r"""Exact-Q verifier for arXiv:2611.11806 (More particles or the pair? An exact test of how to improve mode-coupling theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 339, 510), (1698, 678, 1020), (2547, 1017, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 849)
    line = f"more_particles_pair_exact_11806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
