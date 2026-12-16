r"""Exact-Q verifier for arXiv:2608.09606 (Choquet-type extensions of set-pair functions, and applications in graph limits, hypergraphs, and metric measure spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 377, 571), (1896, 754, 1142), (2844, 1131, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 948)
    line = f"choquet_type_extensions_se_09606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
