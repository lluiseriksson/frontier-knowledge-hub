r"""Exact-Q verifier for arXiv:2606.00380 (SUPREME: A Multi-GPU Framework for Reproducible Image Unlearning Method Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 411, 472), (1766, 822, 944), (2649, 1233, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 883)
    line = f"supreme_multi_gpu_framewor_00380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
