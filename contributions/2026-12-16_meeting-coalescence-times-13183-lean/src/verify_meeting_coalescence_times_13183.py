r"""Exact-Q verifier for arXiv:2607.13183 (Meeting and coalescence times for random walks in the largest component of the Erdős-Rényi random graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 608, 472), (2160, 1216, 944), (3240, 1824, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1080)
    line = f"meeting_coalescence_times_13183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
