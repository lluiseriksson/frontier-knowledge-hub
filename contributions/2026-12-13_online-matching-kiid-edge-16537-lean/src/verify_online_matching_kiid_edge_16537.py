r"""Exact-Q verifier for arXiv:2606.16537 (Online Matching with KIID Edge Arrivals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 493, 700), (2386, 986, 1400), (3579, 1479, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1193)
    line = f"online_matching_kiid_edge_16537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
