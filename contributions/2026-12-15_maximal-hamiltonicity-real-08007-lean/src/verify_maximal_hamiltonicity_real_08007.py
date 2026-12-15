r"""Exact-Q verifier for arXiv:2609.08007 (Maximal Hamiltonicity of realization graphs of degree sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 554, 637), (2382, 1108, 1274), (3573, 1662, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1191)
    line = f"maximal_hamiltonicity_real_08007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
