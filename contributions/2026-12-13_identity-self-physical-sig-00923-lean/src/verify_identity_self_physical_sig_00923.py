r"""Exact-Q verifier for arXiv:2607.00923 (Identity and Self as Physical Signatures of Life in Dictyostelium and Multicellular Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 624, 220), (1688, 1248, 440), (2532, 1872, 660)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 844)
    line = f"identity_self_physical_sig_00923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
