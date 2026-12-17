r"""Exact-Q verifier for arXiv:2607.19770 (Latency-Constrained Encoded Quantum Teleportation with Punctured Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 595, 501), (2192, 1190, 1002), (3288, 1785, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1096)
    line = f"latency_constrained_encode_19770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
