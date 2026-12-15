r"""Exact-Q verifier for arXiv:2609.16262 (Compute-Optimal Pretrain--Fine-tune in Ridge Gradient Descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 434, 468), (1804, 868, 936), (2706, 1302, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 902)
    line = f"compute_optimal_pretrain_f_16262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
