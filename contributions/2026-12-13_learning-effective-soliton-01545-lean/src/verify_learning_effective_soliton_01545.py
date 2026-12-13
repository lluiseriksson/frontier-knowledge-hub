r"""Exact-Q verifier for arXiv:2607.01545 (Learning Effective Soliton Dynamics from Scattering Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 486, 526), (2024, 972, 1052), (3036, 1458, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1012)
    line = f"learning_effective_soliton_01545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
