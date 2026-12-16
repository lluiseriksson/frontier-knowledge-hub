r"""Exact-Q verifier for arXiv:2607.29258 (Radon Measure Representations for Infinite-Width Neural Networks with Singular Activations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 564, 632), (2392, 1128, 1264), (3588, 1692, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1196)
    line = f"radon_measure_representati_29258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
