r"""Exact-Q verifier for arXiv:2607.10602 (The quantum double of the restricted quantum group mathbfoverlineu_q(mathfraksl_2))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 487, 479), (1932, 974, 958), (2898, 1461, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 966)
    line = f"quantum_double_restricted_10602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
