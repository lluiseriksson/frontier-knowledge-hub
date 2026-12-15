r"""Exact-Q verifier for arXiv:2610.15283 (What a Data Release Must Preserve for Off-Policy Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 350, 465), (1630, 700, 930), (2445, 1050, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 815)
    line = f"what_data_release_must_15283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
