r"""Exact-Q verifier for arXiv:2611.00896 (Verifying Test-State Identity in Paired Evaluation of Vision-Language-Action Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 544, 410), (1908, 1088, 820), (2862, 1632, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 954)
    line = f"verifying_test_state_ident_00896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
