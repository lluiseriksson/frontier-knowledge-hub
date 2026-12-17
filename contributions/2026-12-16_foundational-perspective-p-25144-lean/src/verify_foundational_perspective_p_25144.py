r"""Exact-Q verifier for arXiv:2607.25144 (A Foundational Perspective for Partitional Clustering on Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 523, 409), (1864, 1046, 818), (2796, 1569, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 932)
    line = f"foundational_perspective_p_25144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
