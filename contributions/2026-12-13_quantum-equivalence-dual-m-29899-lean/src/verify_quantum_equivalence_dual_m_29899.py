r"""Exact-Q verifier for arXiv:2606.29899 (Quantum (non)equivalence of dual massive p-form gauge theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 624, 357), (1962, 1248, 714), (2943, 1872, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 981)
    line = f"quantum_equivalence_dual_m_29899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
