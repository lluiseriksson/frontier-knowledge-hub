"""Exact-Q verifier for arXiv:2612.00693 (Coding-agent leaderboard model-vs-harness interaction difference-in-differences)."""
import hashlib

def main():
    s_m1_h1, s_m1_h2 = 60, 75
    s_m2_h1, s_m2_h2 = 62, 65
    diff1 = s_m1_h2 - s_m1_h1
    diff2 = s_m2_h2 - s_m2_h1
    assert diff1 == 15 and diff2 == 3 and diff1 - diff2 == 12
    line = f"m1_harness_lift={diff1} m2_harness_lift={diff2} interaction={diff1 - diff2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
