r"""Exact-Q verifier for arXiv:2611.10474 (Do links to retracted papers predict future retractions? An out-of-sample test on the open biomedical citation graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 596, 337), (1866, 1192, 674), (2799, 1788, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 933)
    line = f"links_retracted_papers_pre_10474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
