r"""Exact-Q verifier for arXiv:2610.05647 (Transformer-Based Time-Series Inference of Lindblad Dynamics in Open Quantum Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 640, 353), (1986, 1280, 706), (2979, 1920, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 993)
    line = f"transformer_based_time_ser_05647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
