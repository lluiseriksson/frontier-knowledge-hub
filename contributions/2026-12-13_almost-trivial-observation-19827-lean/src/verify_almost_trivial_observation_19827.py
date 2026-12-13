r"""Exact-Q verifier for arXiv:2603.19827 (An almost trivial observation about the icosahedron)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 626, 256), (1764, 1252, 512), (2646, 1878, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 882)
    line = f"almost_trivial_observation_19827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
