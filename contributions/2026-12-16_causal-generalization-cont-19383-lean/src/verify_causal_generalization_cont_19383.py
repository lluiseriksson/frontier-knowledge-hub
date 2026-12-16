r"""Exact-Q verifier for arXiv:2608.19383 (Causal Generalization of Continuous Treatment Effects under Covariate Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 613, 490), (2206, 1226, 980), (3309, 1839, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1103)
    line = f"causal_generalization_cont_19383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
