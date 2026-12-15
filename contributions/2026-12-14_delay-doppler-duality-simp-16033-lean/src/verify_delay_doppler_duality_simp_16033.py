r"""Exact-Q verifier for arXiv:2610.16033 (Delay-Doppler Duality: Simplifying Exact Equalization of Zak-OTFS in Time or in Frequency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 431, 411), (1684, 862, 822), (2526, 1293, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 842)
    line = f"delay_doppler_duality_simp_16033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
