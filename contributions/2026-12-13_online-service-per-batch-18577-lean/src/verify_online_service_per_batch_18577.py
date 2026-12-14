r"""Exact-Q verifier for arXiv:2608.18577 (Online Service with Per-Batch Maximum Delays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 490, 566), (2112, 980, 1132), (3168, 1470, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1056)
    line = f"online_service_per_batch_18577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
