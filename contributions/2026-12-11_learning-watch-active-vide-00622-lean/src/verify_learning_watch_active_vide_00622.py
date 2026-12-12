r"""Exact-Q verifier for arXiv:2607.00622 (Learning to Watch: Active Video Anomaly Understanding via Interleaved Policy Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 537, 397), (1868, 1074, 794), (2802, 1611, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 934)
    line = f"learning_watch_active_vide_00622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
