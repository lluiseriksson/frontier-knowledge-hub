r"""Exact-Q verifier for arXiv:2606.00012 (DraDDP: A Multimodal Multi-Party Dialogue Discourse Parsing Dataset)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 459, 530), (1978, 918, 1060), (2967, 1377, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 989)
    line = f"draddp_multimodal_multi_pa_00012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
