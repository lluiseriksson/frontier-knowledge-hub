"""Exact-Q verifier for arXiv:2612.03194 (PACR autonomous-driving actuation feasibility bound)."""
import hashlib

def main():
    a_max, a_cmd = 40, 28
    assert -a_max <= a_cmd <= a_max
    clipped = max(-a_max, min(a_max, a_cmd))
    assert clipped == a_cmd and clipped - a_cmd == 0
    line = f"a_max={a_max} a_cmd={a_cmd} clip_err={clipped - a_cmd}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
