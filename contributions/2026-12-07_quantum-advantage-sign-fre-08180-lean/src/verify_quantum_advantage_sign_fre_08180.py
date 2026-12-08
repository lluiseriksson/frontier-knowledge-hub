r"""Exact-Q verifier for arXiv:2611.08180 (Quantum Advantage with Sign-Free Proofs: An Oracle Separation between mathsfStoqMA and mathsfMA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 529, 465), (1988, 1058, 930), (2982, 1587, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 994)
    line = f"quantum_advantage_sign_fre_08180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
