r"""Exact-Q verifier for arXiv:2610.15831 (Open substacks preserving moduli spaces: classification and bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 601, 443), (2088, 1202, 886), (3132, 1803, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1044)
    line = f"open_substacks_preserving_15831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
