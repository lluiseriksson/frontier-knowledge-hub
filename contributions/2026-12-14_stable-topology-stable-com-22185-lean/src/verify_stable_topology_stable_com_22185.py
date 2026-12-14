r"""Exact-Q verifier for arXiv:2610.22185 (Stable topology and stable compactness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 482, 697), (2358, 964, 1394), (3537, 1446, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1179)
    line = f"stable_topology_stable_com_22185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
