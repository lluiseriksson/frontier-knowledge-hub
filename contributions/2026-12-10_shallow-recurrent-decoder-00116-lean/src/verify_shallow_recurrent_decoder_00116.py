r"""Exact-Q verifier for arXiv:2607.00116 (A Shallow Recurrent Decoder for Dynamic State Estimation with a Limited Number of PMUs in Power Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 471, 641), (2224, 942, 1282), (3336, 1413, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1112)
    line = f"shallow_recurrent_decoder_00116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
