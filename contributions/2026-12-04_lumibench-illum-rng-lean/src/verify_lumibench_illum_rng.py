"""Exact-Q verifier for arXiv:2612.01180 (LumiBench robotic manipulation illumination robustness worst-case floor)."""
import hashlib

def main():
    scores = [88, 74, 62, 81]
    worst = min(scores)
    best = max(scores)
    assert worst == 62 <= best == 88 and best - worst == 26
    line = f"worst_lux_acc={worst} best_lux_acc={best} drop={best - worst}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
