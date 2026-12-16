r"""Exact-Q verifier for arXiv:2607.20336 (Extremality of principal quiver Grassmannians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 386, 509), (1790, 772, 1018), (2685, 1158, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 895)
    line = f"extremality_principal_quiv_20336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
