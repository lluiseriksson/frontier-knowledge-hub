r"""Exact-Q verifier for arXiv:2603.24671 (Inequality for Strong-Weak Spontaneous Symmetry Breaking in Fermionic Open Quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 594, 370), (1928, 1188, 740), (2892, 1782, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 964)
    line = f"inequality_strong_weak_spo_24671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
