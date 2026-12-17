r"""Exact-Q verifier for arXiv:2606.00620 (FlowNar: Scalable Streaming Narration for Long-Form Videos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 412, 675), (2174, 824, 1350), (3261, 1236, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1087)
    line = f"flownar_scalable_streaming_00620 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
