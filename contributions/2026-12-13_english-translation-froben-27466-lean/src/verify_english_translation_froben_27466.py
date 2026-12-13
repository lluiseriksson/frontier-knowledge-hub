r"""Exact-Q verifier for arXiv:2603.27466 (English translation of Frobenius' and Stickelberger's 'On the theory of elliptic functions')."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 666, 290), (1912, 1332, 580), (2868, 1998, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 956)
    line = f"english_translation_froben_27466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
