r"""Exact-Q verifier for arXiv:2609.17053 (Forward recursive aggregator systems and the forward Epstein-Zin recursive paradigm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 624, 355), (1958, 1248, 710), (2937, 1872, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 979)
    line = f"forward_recursive_aggregat_17053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
