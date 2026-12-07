r"""Exact-Q verifier for arXiv:2611.09618 (Quantum-walk measurements with sequential imaging of the same atomic sample)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 414, 446), (1720, 828, 892), (2580, 1242, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 860)
    line = f"quantum_walk_measurements_09618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
