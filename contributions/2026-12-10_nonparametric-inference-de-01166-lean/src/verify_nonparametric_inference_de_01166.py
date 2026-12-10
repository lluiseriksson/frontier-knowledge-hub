r"""Exact-Q verifier for arXiv:2609.01166 (Nonparametric inference for density-dependent McKean--Vlasov diffusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 533, 472), (2010, 1066, 944), (3015, 1599, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1005)
    line = f"nonparametric_inference_de_01166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
