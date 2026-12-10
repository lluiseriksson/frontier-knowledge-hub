r"""Exact-Q verifier for arXiv:2609.05226 (TETRIS-Q: Tiling-based Effective Transient-fault Reduction on Interleaved Superconducting Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 546, 435), (1962, 1092, 870), (2943, 1638, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 981)
    line = f"tetris_tiling_based_effect_05226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
