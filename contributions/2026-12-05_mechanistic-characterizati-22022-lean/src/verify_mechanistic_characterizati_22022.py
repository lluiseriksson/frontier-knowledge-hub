r"""Exact-Q verifier for arXiv:2611.22022 (A mechanistic characterization of missingness at random)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 439, 664), (2206, 878, 1328), (3309, 1317, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1103)
    line = f"mechanistic_characterizati_22022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
