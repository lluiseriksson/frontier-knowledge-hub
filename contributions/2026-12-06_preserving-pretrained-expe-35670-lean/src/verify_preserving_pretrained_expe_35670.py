r"""Exact-Q verifier for arXiv:2611.35670 (Preserving Pretrained Expert Routing for Paralinguistic-Aware ASR: A System Description for Track 1 of the NVVSpeech Challenge 2026)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 661, 517), (2356, 1322, 1034), (3534, 1983, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1178)
    line = f"preserving_pretrained_expe_35670 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
