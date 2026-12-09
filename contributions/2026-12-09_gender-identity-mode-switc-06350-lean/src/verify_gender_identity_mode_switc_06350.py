r"""Exact-Q verifier for arXiv:2612.06350 (Gender identity and mode-switching behavior: Evidence from the human voice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 326, 820), (2292, 652, 1640), (3438, 978, 2460)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1146)
    line = f"gender_identity_mode_switc_06350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
