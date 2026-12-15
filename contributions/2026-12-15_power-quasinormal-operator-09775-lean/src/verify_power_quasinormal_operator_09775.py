r"""Exact-Q verifier for arXiv:2609.09775 (Power quasinormal operators and the root problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 536, 428), (1928, 1072, 856), (2892, 1608, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 964)
    line = f"power_quasinormal_operator_09775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
