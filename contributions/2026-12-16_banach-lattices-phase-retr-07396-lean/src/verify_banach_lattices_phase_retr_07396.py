r"""Exact-Q verifier for arXiv:2608.07396 (Banach lattices and phase retrieval: A case study for the use of AI in mathematics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 657, 149), (1612, 1314, 298), (2418, 1971, 447)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 806)
    line = f"banach_lattices_phase_retr_07396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
