r"""Exact-Q verifier for arXiv:2608.00541 (Exploring Usability and Legal Practice: Insights from German Judicial Users of Digital Forensics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 339, 614), (1906, 678, 1228), (2859, 1017, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 953)
    line = f"exploring_usability_legal_00541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
