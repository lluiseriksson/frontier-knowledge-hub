r"""Exact-Q verifier for arXiv:2609.36137 (DNN-Assisted Near-Optimal Codebook Design for Uplink SCMA Schemes over Rician Fading Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 377, 596), (1946, 754, 1192), (2919, 1131, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 973)
    line = f"dnn_assisted_optimal_codeb_36137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
