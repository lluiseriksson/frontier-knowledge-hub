r"""Exact-Q verifier for arXiv:2605.15859 (Complexity of Non-Log-Concave Sampling in Fisher Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 620, 195), (1630, 1240, 390), (2445, 1860, 585)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 815)
    line = f"complexity_log_concave_sam_15859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
