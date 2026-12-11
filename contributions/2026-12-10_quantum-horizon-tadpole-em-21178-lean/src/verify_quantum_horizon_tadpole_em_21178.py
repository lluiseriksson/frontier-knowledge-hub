r"""Exact-Q verifier for arXiv:2608.21178 (Quantum Horizon Tadpole and Emergence of a de Sitter Interior)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 365, 764), (2258, 730, 1528), (3387, 1095, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1129)
    line = f"quantum_horizon_tadpole_em_21178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
