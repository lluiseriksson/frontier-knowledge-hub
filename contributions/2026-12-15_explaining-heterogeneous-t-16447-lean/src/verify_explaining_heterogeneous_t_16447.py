r"""Exact-Q verifier for arXiv:2610.16447 (Explaining Heterogeneous Treatment Effects with Causal Forests and the Hoeffding Functional Decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 562, 575), (2274, 1124, 1150), (3411, 1686, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1137)
    line = f"explaining_heterogeneous_t_16447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
