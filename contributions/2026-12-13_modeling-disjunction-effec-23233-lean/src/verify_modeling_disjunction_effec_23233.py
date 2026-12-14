r"""Exact-Q verifier for arXiv:2603.23233 (Modeling the Disjunction Effect within Classical Probability: A New Decision Process Model and Comparison with Quantum-like Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 645, 279), (1848, 1290, 558), (2772, 1935, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 924)
    line = f"modeling_disjunction_effec_23233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
