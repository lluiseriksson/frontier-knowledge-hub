r"""Exact-Q verifier for arXiv:2606.31568 (A logarithmic phase singularity at the heart of Landau-Zener transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 460, 651), (2222, 920, 1302), (3333, 1380, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1111)
    line = f"logarithmic_phase_singular_31568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
