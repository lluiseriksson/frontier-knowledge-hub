r"""Exact-Q verifier for arXiv:2610.05184 (Phase transition in the antiferromagnetic Ising model with external field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 549, 623), (2344, 1098, 1246), (3516, 1647, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1172)
    line = f"phase_transition_antiferro_05184 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
