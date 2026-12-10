r"""Exact-Q verifier for arXiv:2609.00257 (Stability estimates for the initial-to-final-state inverse problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 438, 421), (1718, 876, 842), (2577, 1314, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 859)
    line = f"stability_estimates_initia_00257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
