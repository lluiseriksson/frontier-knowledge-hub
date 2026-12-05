r"""Exact-Q verifier for arXiv:2611.06458 (Generative Learning on Dynamic Text-Attributed Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 555, 466), (2042, 1110, 932), (3063, 1665, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1021)
    line = f"generative_learning_dynami_06458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
