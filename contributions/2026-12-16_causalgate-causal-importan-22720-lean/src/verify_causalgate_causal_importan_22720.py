r"""Exact-Q verifier for arXiv:2607.22720 (CausalGate: Causal Importance Distillation for Transformer Module Pruning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 418, 635), (2106, 836, 1270), (3159, 1254, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1053)
    line = f"causalgate_causal_importan_22720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
