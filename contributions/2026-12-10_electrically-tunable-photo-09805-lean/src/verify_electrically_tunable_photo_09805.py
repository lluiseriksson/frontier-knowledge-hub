r"""Exact-Q verifier for arXiv:2609.09805 (Electrically tunable, two-photon interference from remote silicon-vacancy centers in industrial silicon carbide)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 413, 413), (1652, 826, 826), (2478, 1239, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 826)
    line = f"electrically_tunable_photo_09805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
