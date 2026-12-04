"""Exact-Q verifier for arXiv:2612.02474 (LeBox self-resetting robot evaluation human-time elimination)."""
import hashlib

def main():
    trials, t_robot, t_human = 200, 15, 45
    manual_tot = trials * (t_robot + t_human)
    lebox_tot = trials * t_robot
    assert manual_tot - lebox_tot == trials * t_human == 9000
    line = f"trials={trials} manual_s={manual_tot} lebox_s={lebox_tot} saved_s={manual_tot - lebox_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
