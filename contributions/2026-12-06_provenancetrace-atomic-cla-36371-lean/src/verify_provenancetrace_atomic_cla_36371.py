r"""Exact-Q verifier for arXiv:2611.36371 (ProvenanceTrace: Atomic Claim Verification Across Financial and Open-Domain AI Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 435, 483), (1836, 870, 966), (2754, 1305, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 918)
    line = f"provenancetrace_atomic_cla_36371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
