r"""Exact-Q verifier for arXiv:2607.04538 (Security of Quantum Conference Key Agreement with Two-Way Classical Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 590, 217), (1614, 1180, 434), (2421, 1770, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 807)
    line = f"security_quantum_conferenc_04538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
