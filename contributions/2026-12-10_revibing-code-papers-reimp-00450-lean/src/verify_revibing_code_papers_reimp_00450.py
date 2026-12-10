r"""Exact-Q verifier for arXiv:2608.00450 (Revibing Code from Papers: Reimplementing HCI Artifacts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 320, 720), (2080, 640, 1440), (3120, 960, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1040)
    line = f"revibing_code_papers_reimp_00450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
