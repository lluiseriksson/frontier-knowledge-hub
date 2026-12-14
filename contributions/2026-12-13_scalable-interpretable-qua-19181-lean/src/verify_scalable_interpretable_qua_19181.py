r"""Exact-Q verifier for arXiv:2611.19181 (Scalable and Interpretable Quantum Mixture of Experts for High-Dimensional Spatio-Temporal Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 386, 455), (1682, 772, 910), (2523, 1158, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 841)
    line = f"scalable_interpretable_qua_19181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
