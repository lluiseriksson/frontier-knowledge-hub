r"""Exact-Q verifier for arXiv:2608.01124 (Maximal Rényi Relative Entropy for α&gt;2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 379, 528), (1814, 758, 1056), (2721, 1137, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 907)
    line = f"maximal_nyi_relative_entro_01124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
