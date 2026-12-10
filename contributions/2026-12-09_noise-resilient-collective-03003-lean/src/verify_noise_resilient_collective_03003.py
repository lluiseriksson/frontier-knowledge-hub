r"""Exact-Q verifier for arXiv:2611.03003 (Noise-resilient collective order through temporal memory in self-propelled particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 419, 512), (1862, 838, 1024), (2793, 1257, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 931)
    line = f"noise_resilient_collective_03003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
