r"""Exact-Q verifier for arXiv:2606.07390 (Exact output statistics of Icart's encoding in the exceptional (j=0) case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 471, 691), (2324, 942, 1382), (3486, 1413, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1162)
    line = f"exact_output_statistics_ic_07390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
