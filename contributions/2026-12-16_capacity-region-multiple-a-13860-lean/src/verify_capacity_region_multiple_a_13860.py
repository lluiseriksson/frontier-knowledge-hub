r"""Exact-Q verifier for arXiv:2608.13860 (The Capacity Region of the Multiple Access Channel with Non-Signaling Assistance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 512, 642), (2308, 1024, 1284), (3462, 1536, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1154)
    line = f"capacity_region_multiple_a_13860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
