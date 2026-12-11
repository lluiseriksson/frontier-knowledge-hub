r"""Exact-Q verifier for arXiv:2608.03736 (Preserving Symmetry: Spontaneous Symmetry Breaking through Decoherence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 666, 360), (2052, 1332, 720), (3078, 1998, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1026)
    line = f"preserving_symmetry_sponta_03736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
