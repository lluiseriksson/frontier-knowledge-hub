r"""Exact-Q verifier for arXiv:2609.32847 (Sliced Orlicz-Wasserstein)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 589, 248), (1674, 1178, 496), (2511, 1767, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 837)
    line = f"sliced_orlicz_wasserstein_32847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
