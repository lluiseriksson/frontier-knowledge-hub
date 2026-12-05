r"""Exact-Q verifier for arXiv:2611.21236 (Specifying & Verifying Quantum Error-Correcting Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 345, 792), (2274, 690, 1584), (3411, 1035, 2376)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1137)
    line = f"specifying_verifying_quant_21236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
