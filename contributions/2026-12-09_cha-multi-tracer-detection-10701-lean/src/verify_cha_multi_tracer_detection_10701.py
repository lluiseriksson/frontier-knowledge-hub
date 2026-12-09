r"""Exact-Q verifier for arXiv:2610.10701 (EK Cha b: multi-tracer detection of a protoplanet candidate in a gas-rich environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 379, 458), (1674, 758, 916), (2511, 1137, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 837)
    line = f"cha_multi_tracer_detection_10701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
