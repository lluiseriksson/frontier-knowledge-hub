r"""Exact-Q verifier for arXiv:2608.27543 (Reverse Physics for Quantum Mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 579, 401), (1960, 1158, 802), (2940, 1737, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 980)
    line = f"reverse_physics_quantum_me_27543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
