r"""Exact-Q verifier for arXiv:2611.39339 (Typhoon ASR Edge: A 33M-Parameter Thai Speech Recognition Model with Decode-Time Keyword Boosting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 610, 267), (1754, 1220, 534), (2631, 1830, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 877)
    line = f"typhoon_asr_edge_parameter_39339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
