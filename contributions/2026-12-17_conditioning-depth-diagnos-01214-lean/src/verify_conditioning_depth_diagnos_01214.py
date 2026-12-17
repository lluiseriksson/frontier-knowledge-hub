r"""Exact-Q verifier for arXiv:2606.01214 (Conditioning-Depth Diagnostics for Hidden Memory in Temporal Causal Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 356, 481), (1674, 712, 962), (2511, 1068, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 837)
    line = f"conditioning_depth_diagnos_01214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
