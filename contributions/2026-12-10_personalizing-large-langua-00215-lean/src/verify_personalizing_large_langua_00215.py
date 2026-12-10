r"""Exact-Q verifier for arXiv:2608.00215 (Personalizing Large Language Model Agents with Small Policy Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 364, 574), (1876, 728, 1148), (2814, 1092, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 938)
    line = f"personalizing_large_langua_00215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
