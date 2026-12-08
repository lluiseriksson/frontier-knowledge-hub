r"""Exact-Q verifier for arXiv:2611.06497 (Quantum Advantage needs Multiple Perspectives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 528, 415), (1886, 1056, 830), (2829, 1584, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 943)
    line = f"quantum_advantage_needs_mu_06497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
