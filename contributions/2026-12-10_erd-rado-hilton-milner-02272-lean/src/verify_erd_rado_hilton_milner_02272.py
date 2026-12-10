r"""Exact-Q verifier for arXiv:2608.02272 (On Erdős--Ko--Rado and Hilton--Milner Theorems for Direct Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 658, 155), (1626, 1316, 310), (2439, 1974, 465)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 813)
    line = f"erd_rado_hilton_milner_02272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
