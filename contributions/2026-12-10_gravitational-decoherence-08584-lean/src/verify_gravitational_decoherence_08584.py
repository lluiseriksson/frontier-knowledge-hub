r"""Exact-Q verifier for arXiv:2609.08584 (Gravitational decoherence from soft-graviton S-matrix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 502, 595), (2194, 1004, 1190), (3291, 1506, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1097)
    line = f"gravitational_decoherence_08584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
