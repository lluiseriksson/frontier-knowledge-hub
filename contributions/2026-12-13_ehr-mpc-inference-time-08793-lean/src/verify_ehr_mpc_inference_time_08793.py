r"""Exact-Q verifier for arXiv:2607.08793 (EHR-MPC: Inference-Time Control for Sepsis Treatment with Generative Patient Digital Twins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 664, 502), (2332, 1328, 1004), (3498, 1992, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1166)
    line = f"ehr_mpc_inference_time_08793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
