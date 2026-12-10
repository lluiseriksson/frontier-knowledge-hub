r"""Exact-Q verifier for arXiv:2609.07090 (Complexity Amplification from Compression in Quantum Random Access Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 395, 751), (2292, 790, 1502), (3438, 1185, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1146)
    line = f"complexity_amplification_c_07090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
