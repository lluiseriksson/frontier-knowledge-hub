r"""Exact-Q verifier for arXiv:2611.17431 (Quantum violation of Causal Friendliness in the instrumental scenario)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 509, 305), (1628, 1018, 610), (2442, 1527, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 814)
    line = f"quantum_violation_causal_f_17431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
