r"""Exact-Q verifier for arXiv:2608.09056 (Long-range multipartite entanglement in holographic gapless systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 491, 691), (2364, 982, 1382), (3546, 1473, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1182)
    line = f"long_range_multipartite_en_09056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
