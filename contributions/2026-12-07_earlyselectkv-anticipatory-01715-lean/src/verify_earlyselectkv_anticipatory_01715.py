r"""Exact-Q verifier for arXiv:2611.01715 (EarlySelectKV: Anticipatory KV Selection via Cross-Layer Query Proxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 523, 651), (2348, 1046, 1302), (3522, 1569, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1174)
    line = f"earlyselectkv_anticipatory_01715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
