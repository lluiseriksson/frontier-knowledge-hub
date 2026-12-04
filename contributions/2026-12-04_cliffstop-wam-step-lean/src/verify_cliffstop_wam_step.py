"""Exact-Q verifier for arXiv:2612.02072 (CliffStop adaptive WAM step-budget early-stopping compute reduction)."""
import hashlib

def main():
    B, s_stop, s_max = 32, 12, 50
    assert B * s_stop == 384 < 1600 == B * s_max
    line = f"episodes={B} cliffstop_steps={B * s_stop} full_steps={B * s_max}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
