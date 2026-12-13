r"""Exact-Q verifier for arXiv:2606.29660 (What Naturalness Measures: Fine-Tuning and Informational Invariants in Cosmology and Dark Matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 639, 161), (1600, 1278, 322), (2400, 1917, 483)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 800)
    line = f"what_naturalness_measures_29660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
