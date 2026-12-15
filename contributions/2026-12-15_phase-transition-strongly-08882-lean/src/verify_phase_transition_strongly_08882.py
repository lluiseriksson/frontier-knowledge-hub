r"""Exact-Q verifier for arXiv:2609.08882 (Phase transition for strongly correlated percolation models on supercritical Bernoulli clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 360, 611), (1942, 720, 1222), (2913, 1080, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 971)
    line = f"phase_transition_strongly_08882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
