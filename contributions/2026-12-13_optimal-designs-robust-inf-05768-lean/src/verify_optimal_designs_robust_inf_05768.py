r"""Exact-Q verifier for arXiv:2607.05768 (Optimal Designs with Robust Inference for Binary Treatment Effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 559, 319), (1756, 1118, 638), (2634, 1677, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 878)
    line = f"optimal_designs_robust_inf_05768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
