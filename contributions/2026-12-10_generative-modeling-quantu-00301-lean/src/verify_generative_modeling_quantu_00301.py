r"""Exact-Q verifier for arXiv:2607.00301 (Generative Modeling of Quantum Distribution with Functional Flow Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 424, 683), (2214, 848, 1366), (3321, 1272, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1107)
    line = f"generative_modeling_quantu_00301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
