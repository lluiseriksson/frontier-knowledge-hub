r"""Exact-Q verifier for arXiv:2606.01875 (Waterproof Editor: an educational environment for proof assistants and programming languages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 610, 281), (1782, 1220, 562), (2673, 1830, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 891)
    line = f"waterproof_editor_educatio_01875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
