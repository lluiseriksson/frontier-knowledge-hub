"""Exact-Q verifier for arXiv:2612.04204 (CORO-V multi-frame temporal orientation smoothness)."""
import hashlib

def main():
    t1, t2, t3 = 10, 28, 45
    tv = abs(t2 - t1) + abs(t3 - t2)
    net = abs(t3 - t1)
    assert tv == net == 35
    # Jittered frame t2'=50 increases TV strictly above net
    tv_jit = abs(50 - t1) + abs(t3 - 50)
    assert tv_jit == 45 > net
    line = f"monotone_tv={tv} net={net} jitter_tv={tv_jit}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
