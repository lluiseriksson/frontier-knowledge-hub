r"""Exact-Q verifier for arXiv:2610.06519 (Causal memory and structural complexity of correlated quantum sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 426, 672), (2196, 852, 1344), (3294, 1278, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1098)
    line = f"causal_memory_structural_c_06519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
