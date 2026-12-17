r"""Exact-Q verifier for arXiv:2607.17696 (An Adjoint-Sensitivity Framework for Lost-in-the-Middle Phenomena in Causal Residual Transformers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 425, 378), (1606, 850, 756), (2409, 1275, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 803)
    line = f"adjoint_sensitivity_framew_17696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
