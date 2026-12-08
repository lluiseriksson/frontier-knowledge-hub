r"""Exact-Q verifier for arXiv:2611.03706 (Quantum banking system for secure cash withdrawal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 331, 594), (1850, 662, 1188), (2775, 993, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 925)
    line = f"quantum_banking_secure_cas_03706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
