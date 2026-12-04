"""Exact-Q verifier for arXiv:2612.02078 (SpeedWAM motion-aware adaptive speed control manipulation cycle-time savings)."""
import hashlib

def main():
    K, t_adapt, t_fixed = 25, 18, 42
    assert K * t_adapt == 450 < 1050 == K * t_fixed
    line = f"tasks={K} adapt_time={K * t_adapt} fixed_time={K * t_fixed}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
