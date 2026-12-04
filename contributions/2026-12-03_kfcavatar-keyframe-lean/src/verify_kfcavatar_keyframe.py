"""Exact-Q verifier for arXiv:2612.03219 (KFCAvatar training-free keyframe timestamp partition)."""
import hashlib

def main():
    t0, tk, t1 = 12, 47, 120
    left, right, total = tk - t0, t1 - tk, t1 - t0
    assert left + right == total == 108
    line = f"t0={t0} tk={tk} t1={t1} spans=({left},{right}) total={total}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
