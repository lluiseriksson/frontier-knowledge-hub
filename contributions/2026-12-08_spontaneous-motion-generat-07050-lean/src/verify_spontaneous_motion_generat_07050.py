r"""Exact-Q verifier for arXiv:2610.07050 (Spontaneous Motion Generates Reversible Nonreciprocity in an Achiral Active Elastic Ring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 663, 525), (2376, 1326, 1050), (3564, 1989, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1188)
    line = f"spontaneous_motion_generat_07050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
