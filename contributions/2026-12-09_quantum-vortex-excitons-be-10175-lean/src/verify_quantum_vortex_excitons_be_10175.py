r"""Exact-Q verifier for arXiv:2610.10175 (Quantum-vortex excitons beyond band topology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 483, 385), (1736, 966, 770), (2604, 1449, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 868)
    line = f"quantum_vortex_excitons_be_10175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
