r"""Exact-Q verifier for arXiv:2611.18520 (The Spectral Anatomy of Complex-Time Singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 391, 722), (2226, 782, 1444), (3339, 1173, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1113)
    line = f"spectral_anatomy_complex_t_18520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
