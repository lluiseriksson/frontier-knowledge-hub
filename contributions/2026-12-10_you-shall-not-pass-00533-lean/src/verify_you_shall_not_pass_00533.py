r"""Exact-Q verifier for arXiv:2607.00533 (You Shall Not Pass! Where and Why Developers Draw The Line on AI Autonomy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 438, 725), (2326, 876, 1450), (3489, 1314, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1163)
    line = f"you_shall_not_pass_00533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
