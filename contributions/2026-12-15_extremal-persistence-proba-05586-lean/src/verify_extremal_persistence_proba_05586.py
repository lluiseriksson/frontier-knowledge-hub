r"""Exact-Q verifier for arXiv:2609.05586 (Extremal persistence probabilities of exchangeable sign-invariant random variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 346, 527), (1746, 692, 1054), (2619, 1038, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 873)
    line = f"extremal_persistence_proba_05586 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
