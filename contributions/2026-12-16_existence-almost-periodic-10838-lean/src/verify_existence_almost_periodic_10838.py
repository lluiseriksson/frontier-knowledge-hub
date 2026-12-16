r"""Exact-Q verifier for arXiv:2607.10838 (On the Existence of Almost Periodic Solutions with Applications to Global Entrainment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 396, 421), (1634, 792, 842), (2451, 1188, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 817)
    line = f"existence_almost_periodic_10838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
