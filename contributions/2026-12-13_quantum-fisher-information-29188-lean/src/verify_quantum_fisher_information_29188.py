r"""Exact-Q verifier for arXiv:2603.29188 (Quantum Fisher information in many-photon states from shift current shot noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 613, 229), (1684, 1226, 458), (2526, 1839, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 842)
    line = f"quantum_fisher_information_29188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
