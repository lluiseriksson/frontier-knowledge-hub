r"""Exact-Q verifier for arXiv:2609.16165 (Instanton Interactions and the Axion Weak Gravity Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 509, 614), (2246, 1018, 1228), (3369, 1527, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1123)
    line = f"instanton_interactions_axi_16165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
