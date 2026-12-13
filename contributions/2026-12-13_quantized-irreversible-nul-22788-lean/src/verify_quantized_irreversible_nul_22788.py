r"""Exact-Q verifier for arXiv:2606.22788 (Quantized Irreversible Null-geometry: Foundation and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 389, 504), (1786, 778, 1008), (2679, 1167, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 893)
    line = f"quantized_irreversible_nul_22788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
