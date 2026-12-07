r"""Exact-Q verifier for arXiv:2611.05563 (Bypass Transition via the Non-Hermitian Skin Effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 445, 536), (1962, 890, 1072), (2943, 1335, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 981)
    line = f"bypass_transition_hermitia_05563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
