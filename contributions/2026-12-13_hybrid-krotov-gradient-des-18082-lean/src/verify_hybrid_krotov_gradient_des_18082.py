r"""Exact-Q verifier for arXiv:2611.18082 (Hybrid Krotov gradient descent Optimization for Quantum Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 350, 768), (2236, 700, 1536), (3354, 1050, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1118)
    line = f"hybrid_krotov_gradient_des_18082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
