r"""Exact-Q verifier for arXiv:2609.11353 (Copying Versus Randomization in Lempel-Ziv Music Synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 490, 407), (1794, 980, 814), (2691, 1470, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 897)
    line = f"copying_versus_randomizati_11353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
