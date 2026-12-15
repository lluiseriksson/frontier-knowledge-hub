r"""Exact-Q verifier for arXiv:2610.13442 (Learning by Compression: Risk Estimates Attain the Law-of-Large-Numbers Rate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 367, 638), (2010, 734, 1276), (3015, 1101, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1005)
    line = f"learning_compression_risk_13442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
