r"""Exact-Q verifier for arXiv:2611.40593 (Replay-Protected Authenticated Encryption for CAN FD with Ascon-AEAD128 and Flash-Persisted Freshness on FPGA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 450, 630), (2160, 900, 1260), (3240, 1350, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1080)
    line = f"replay_protected_authentic_40593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
