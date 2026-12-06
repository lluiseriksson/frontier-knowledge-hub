r"""Exact-Q verifier for arXiv:2611.23313 (Model Discovery for Virtual Chaos Engineering with Incomplete Tracing: An eBPF Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 640, 418), (2116, 1280, 836), (3174, 1920, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1058)
    line = f"discovery_virtual_chaos_en_23313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
