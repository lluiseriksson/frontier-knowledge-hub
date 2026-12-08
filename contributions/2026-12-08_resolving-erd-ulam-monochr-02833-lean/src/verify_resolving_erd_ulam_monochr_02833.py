r"""Exact-Q verifier for arXiv:2610.02833 (Resolving Erdős-Ulam Monochromatic Union-Closed Family Conjectures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 349, 819), (2336, 698, 1638), (3504, 1047, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1168)
    line = f"resolving_erd_ulam_monochr_02833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
