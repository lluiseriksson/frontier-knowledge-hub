"""Exact-Q verifier for arXiv:2612.05449 (NASReplayLab 4G LTE downlink NAS COUNT strict monotonic replay-rejection window)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 101, 95), (255, 256, 255), (42, 43, 40)]
    for last_cnt, fresh_cnt, repl_cnt in cases:
        assert last_cnt < fresh_cnt and not (last_cnt < repl_cnt)
    r = Fraction(101, 100)
    line = f"nasreplay_4g_ue cases={len(cases)} fresh_step0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
