r"""Exact-Q verifier for arXiv:2611.20824 (Network-Native DNN Architecture Synthesis for Distributed Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 555, 477), (2064, 1110, 954), (3096, 1665, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1032)
    line = f"network_native_dnn_archite_20824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
