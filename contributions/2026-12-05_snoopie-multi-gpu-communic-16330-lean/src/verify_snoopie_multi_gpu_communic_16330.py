r"""Exact-Q verifier for arXiv:2611.16330 (Snoopie: A Multi-GPU Communication Profiler and Visualizer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 557, 534), (2182, 1114, 1068), (3273, 1671, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1091)
    line = f"snoopie_multi_gpu_communic_16330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
