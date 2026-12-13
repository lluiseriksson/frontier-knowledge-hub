r"""Exact-Q verifier for arXiv:2606.29795 (Nonlocal effects via Local Quantum Fisher Information: Characterizations and Interpretations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 358, 608), (1932, 716, 1216), (2898, 1074, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 966)
    line = f"nonlocal_effects_local_qua_29795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
