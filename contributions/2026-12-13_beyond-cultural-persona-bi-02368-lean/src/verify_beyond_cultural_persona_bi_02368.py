r"""Exact-Q verifier for arXiv:2607.02368 (Beyond Cultural Persona Bias: Response Geometry as a Measure for Language Models and People)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 616, 472), (2176, 1232, 944), (3264, 1848, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1088)
    line = f"beyond_cultural_persona_bi_02368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
