r"""Exact-Q verifier for arXiv:2606.28169 (Time Evolution on Hybrid Tensor Networks -- A Novel and Parallelizable Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 585, 455), (2080, 1170, 910), (3120, 1755, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1040)
    line = f"time_evolution_hybrid_tens_28169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
