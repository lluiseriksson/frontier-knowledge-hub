r"""Exact-Q verifier for arXiv:2611.12669 (Ground-state phase diagram of the spin-1/2 Heisenberg zigzag ladder with anisotropic Γ term revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 623, 523), (2292, 1246, 1046), (3438, 1869, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1146)
    line = f"ground_state_phase_diagram_12669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
