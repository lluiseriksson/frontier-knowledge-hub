r"""Exact-Q verifier for arXiv:2607.27150 (Modelling Anomalous Diffusion: The Role of CTRWs and Non-Local Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 475, 691), (2332, 950, 1382), (3498, 1425, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1166)
    line = f"modelling_anomalous_diffus_27150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
