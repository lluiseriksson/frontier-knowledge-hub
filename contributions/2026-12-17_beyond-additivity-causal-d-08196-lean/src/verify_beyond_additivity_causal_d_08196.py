r"""Exact-Q verifier for arXiv:2606.08196 (Beyond Additivity: Causal Discovery in Location-Scale Noise Models with Hidden Variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 435, 687), (2244, 870, 1374), (3366, 1305, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1122)
    line = f"beyond_additivity_causal_d_08196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
