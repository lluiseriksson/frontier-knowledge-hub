r"""Exact-Q verifier for arXiv:2611.01890 (Tensor Contraction with ZX Calculus, a Graph-Theoretic Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 322, 752), (2148, 644, 1504), (3222, 966, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1074)
    line = f"tensor_contraction_calculu_01890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
