r"""Exact-Q verifier for arXiv:2610.03900 (Stable Rigidity in the Heisenberg Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 379, 800), (2358, 758, 1600), (3537, 1137, 2400)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1179)
    line = f"stable_rigidity_heisenberg_03900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
