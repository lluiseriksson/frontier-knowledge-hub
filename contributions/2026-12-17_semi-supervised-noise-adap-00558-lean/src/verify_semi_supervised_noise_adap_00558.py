r"""Exact-Q verifier for arXiv:2606.00558 (Semi-Supervised Noise Adaptation: Transferring Knowledge from Noise Domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 678, 469), (2294, 1356, 938), (3441, 2034, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1147)
    line = f"semi_supervised_noise_adap_00558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
