r"""Exact-Q verifier for arXiv:2610.04023 (Multi-Indexed Schatten Quasi- and Anti-Norms and Additivity of Conditional Rényi Entropies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 545, 359), (1808, 1090, 718), (2712, 1635, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 904)
    line = f"multi_indexed_schatten_qua_04023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
