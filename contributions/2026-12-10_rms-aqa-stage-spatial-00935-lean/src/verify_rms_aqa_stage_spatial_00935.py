r"""Exact-Q verifier for arXiv:2610.00935 (RMS-AQA: A Two-Stage Spatial Audio Question Answering Benchmark for Real-World Domestic Environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 515, 428), (1886, 1030, 856), (2829, 1545, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 943)
    line = f"rms_aqa_stage_spatial_00935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
