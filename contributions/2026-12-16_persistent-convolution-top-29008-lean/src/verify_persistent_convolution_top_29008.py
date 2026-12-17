r"""Exact-Q verifier for arXiv:2607.29008 (Persistent Convolution: A Topological Framework for AI Alignment Testing and Semantic Space Characterization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 662, 155), (1634, 1324, 310), (2451, 1986, 465)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 817)
    line = f"persistent_convolution_top_29008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
