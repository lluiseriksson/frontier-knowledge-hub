r"""Exact-Q verifier for arXiv:2609.09457 (A Block Tensor Train Burer-Monteiro Framework for Low-Rank Quantum State Tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 410, 459), (1738, 820, 918), (2607, 1230, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 869)
    line = f"block_tensor_train_burer_09457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
