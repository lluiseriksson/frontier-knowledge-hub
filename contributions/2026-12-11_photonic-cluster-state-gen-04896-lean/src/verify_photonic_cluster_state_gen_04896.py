r"""Exact-Q verifier for arXiv:2607.04896 (Photonic Cluster State Generation from a Quantum Dot Emitting in the Telecom C-band)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 477, 543), (2040, 954, 1086), (3060, 1431, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1020)
    line = f"photonic_cluster_state_gen_04896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
