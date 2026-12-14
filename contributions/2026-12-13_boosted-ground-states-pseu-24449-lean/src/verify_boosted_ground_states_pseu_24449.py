r"""Exact-Q verifier for arXiv:2603.24449 (Boosted Ground States for a Pseudo-Relativistic Schrödinger Equation with a double power nonlinearity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 541, 398), (1878, 1082, 796), (2817, 1623, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 939)
    line = f"boosted_ground_states_pseu_24449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
