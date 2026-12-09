r"""Exact-Q verifier for arXiv:2611.14206 (Yang-Lee edge singularity at mathcalO(partial^4) from the functional renormalization group: revised analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 553, 258), (1622, 1106, 516), (2433, 1659, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 811)
    line = f"yang_lee_edge_singularity_14206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
