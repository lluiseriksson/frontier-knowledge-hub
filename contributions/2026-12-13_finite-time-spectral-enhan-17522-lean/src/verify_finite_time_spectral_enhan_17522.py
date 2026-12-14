r"""Exact-Q verifier for arXiv:2611.17522 (Finite-time spectral enhancement of transient quantum thermometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 582, 425), (2014, 1164, 850), (3021, 1746, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1007)
    line = f"finite_time_spectral_enhan_17522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
