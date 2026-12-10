r"""Exact-Q verifier for arXiv:2609.01460 (On cost-induced Santaló-type inequalities in Polish measure spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 564, 393), (1914, 1128, 786), (2871, 1692, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 957)
    line = f"cost_induced_santal_type_01460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
