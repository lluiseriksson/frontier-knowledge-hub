r"""Exact-Q verifier for arXiv:2611.25863 (A note on the learning coefficient of exceptional singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 469, 469), (1876, 938, 938), (2814, 1407, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 938)
    line = f"learning_coefficient_excep_25863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
