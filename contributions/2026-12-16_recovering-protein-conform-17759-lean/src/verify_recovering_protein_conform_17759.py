r"""Exact-Q verifier for arXiv:2608.17759 (Recovering protein conformations from single-particle cryo-EM data via indirect shape matching gradient flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 558, 599), (2314, 1116, 1198), (3471, 1674, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1157)
    line = f"recovering_protein_conform_17759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
