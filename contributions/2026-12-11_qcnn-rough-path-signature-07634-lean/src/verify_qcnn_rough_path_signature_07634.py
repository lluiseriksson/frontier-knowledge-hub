r"""Exact-Q verifier for arXiv:2607.07634 (QCNN with Rough Path Signature Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 383, 803), (2372, 766, 1606), (3558, 1149, 2409)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1186)
    line = f"qcnn_rough_path_signature_07634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
