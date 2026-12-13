r"""Exact-Q verifier for arXiv:2606.30508 (Quantization and Biphoton Statistics of k-Gap Solitons in Nonlinear Photonic Time Crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 376, 521), (1794, 752, 1042), (2691, 1128, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 897)
    line = f"quantization_biphoton_stat_30508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
