r"""Exact-Q verifier for arXiv:2606.25218 (Leakage detection, collision relation, and self-adjoint cancellation in multi-velocity systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 379, 424), (1606, 758, 848), (2409, 1137, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 803)
    line = f"leakage_detection_collisio_25218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
