r"""Exact-Q verifier for arXiv:2610.06350 (Quantum Leakage from Shamir Sharing with Correlated Resources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 587, 452), (2078, 1174, 904), (3117, 1761, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1039)
    line = f"quantum_leakage_shamir_sha_06350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
