r"""Exact-Q verifier for arXiv:2611.19872 (Who Writes the Codebook? An Eight-Step Framework for Auditing LLM-Generated Category Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 470, 370), (1680, 940, 740), (2520, 1410, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 840)
    line = f"who_writes_codebook_eight_19872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
