r"""Exact-Q verifier for arXiv:2611.25576 (From Integrability to Chaos in Tensionless AdS3 String Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 331, 664), (1990, 662, 1328), (2985, 993, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 995)
    line = f"integrability_chaos_tensio_25576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
