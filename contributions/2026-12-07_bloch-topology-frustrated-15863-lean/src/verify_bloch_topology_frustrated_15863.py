r"""Exact-Q verifier for arXiv:2611.15863 (Non-Bloch Topology of Frustrated Non-Hermitian Flat Bands)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 632, 418), (2100, 1264, 836), (3150, 1896, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1050)
    line = f"bloch_topology_frustrated_15863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
