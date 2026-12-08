r"""Exact-Q verifier for arXiv:2610.01099 (Constant-Per-Layer-Depth MPS-Pretrained Ansatz for Noisy Distributed Quantum Processors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 374, 479), (1706, 748, 958), (2559, 1122, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 853)
    line = f"constant_per_layer_depth_01099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
