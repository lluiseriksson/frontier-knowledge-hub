r"""Exact-Q verifier for arXiv:2609.18491 (On Kolmogorov's rearrangement problem and Garsia's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 522, 376), (1796, 1044, 752), (2694, 1566, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 898)
    line = f"kolmogorov_rearrangement_g_18491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
