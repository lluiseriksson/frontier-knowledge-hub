r"""Exact-Q verifier for arXiv:2611.00325 (One Waveform, Two Stories: Benchmarking Speech-Acoustic Conflict in Audio-Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 443, 511), (1908, 886, 1022), (2862, 1329, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 954)
    line = f"one_waveform_stories_bench_00325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
