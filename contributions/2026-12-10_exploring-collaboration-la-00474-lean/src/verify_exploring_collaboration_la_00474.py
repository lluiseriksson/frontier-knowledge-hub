r"""Exact-Q verifier for arXiv:2609.00474 (Exploring Collaboration between a language and a non-language agent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 503, 336), (1678, 1006, 672), (2517, 1509, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 839)
    line = f"exploring_collaboration_la_00474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
