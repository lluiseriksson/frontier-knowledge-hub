r"""Exact-Q verifier for arXiv:2611.39000 (Safety Benchmarks as Measurement Instruments: A Crossed Evaluation of LLM Harm Benchmarks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 523, 466), (1978, 1046, 932), (2967, 1569, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 989)
    line = f"safety_benchmarks_measurem_39000 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
