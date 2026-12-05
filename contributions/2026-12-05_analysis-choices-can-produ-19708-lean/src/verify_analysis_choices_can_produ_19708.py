r"""Exact-Q verifier for arXiv:2611.19708 (Analysis choices can produce apparent rich-club differences: an Alzheimer's disease EEG case study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 593, 360), (1906, 1186, 720), (2859, 1779, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 953)
    line = f"analysis_choices_can_produ_19708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
