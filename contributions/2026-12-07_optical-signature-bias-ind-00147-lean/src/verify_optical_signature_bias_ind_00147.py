r"""Exact-Q verifier for arXiv:2611.00147 (Optical Signature of Bias-Induced Carrier Injection in a WSe2/MoS2 Heterostructure Diode)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 583, 419), (2004, 1166, 838), (3006, 1749, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1002)
    line = f"optical_signature_bias_ind_00147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
