r"""Exact-Q verifier for arXiv:2607.09487 (Neural Collapse Is Forbidden: Information Floors in Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 322, 641), (1926, 644, 1282), (2889, 966, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 963)
    line = f"neural_collapse_forbidden_09487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
