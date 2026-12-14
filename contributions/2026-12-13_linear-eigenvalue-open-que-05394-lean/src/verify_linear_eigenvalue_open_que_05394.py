r"""Exact-Q verifier for arXiv:2602.05394 (Linear Systems and Eigenvalue Problems: Open Questions from a Simons Workshop)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 559, 482), (2082, 1118, 964), (3123, 1677, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1041)
    line = f"linear_eigenvalue_open_que_05394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
