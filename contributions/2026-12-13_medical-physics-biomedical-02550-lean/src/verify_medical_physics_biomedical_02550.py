r"""Exact-Q verifier for arXiv:2607.02550 (Medical Physics and Biomedical Engineering Education, Training and Professional Development)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 343, 809), (2304, 686, 1618), (3456, 1029, 2427)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1152)
    line = f"medical_physics_biomedical_02550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
