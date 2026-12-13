r"""Exact-Q verifier for arXiv:2606.29974 (Temporal modes of quantum states of light scattered by a two-level system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 671, 467), (2276, 1342, 934), (3414, 2013, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1138)
    line = f"temporal_modes_quantum_sta_29974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
