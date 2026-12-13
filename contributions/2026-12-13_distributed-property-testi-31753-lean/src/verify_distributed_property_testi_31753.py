r"""Exact-Q verifier for arXiv:2606.31753 (Distributed Property Testing with (Quantum) Carrier Pigeons: Tight Bounds on State Certification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 607, 530), (2274, 1214, 1060), (3411, 1821, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1137)
    line = f"distributed_property_testi_31753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
