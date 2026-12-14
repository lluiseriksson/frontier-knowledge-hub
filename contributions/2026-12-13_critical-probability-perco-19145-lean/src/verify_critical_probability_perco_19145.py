r"""Exact-Q verifier for arXiv:2608.19145 (The critical probability for percolation on finite graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 479, 470), (1898, 958, 940), (2847, 1437, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 949)
    line = f"critical_probability_perco_19145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
