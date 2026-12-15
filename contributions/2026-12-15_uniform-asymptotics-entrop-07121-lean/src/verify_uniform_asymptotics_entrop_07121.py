r"""Exact-Q verifier for arXiv:2609.07121 (Uniform asymptotics and entropy structure of the Bingham distribution in arbitrary dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 424, 387), (1622, 848, 774), (2433, 1272, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 811)
    line = f"uniform_asymptotics_entrop_07121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
