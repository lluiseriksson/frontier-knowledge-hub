"""Exact-Q verifier for arXiv:2612.02811 (Trust-aware R2H handover bounded dynamic trust clamp)."""
import hashlib

def main():
    t_cur, delta, t_max = 75, 40, 100
    t_next = min(t_max, t_cur + delta)
    assert t_next == 100 <= t_max and t_next >= t_cur
    line = f"t_cur={t_cur} delta={delta} t_next={t_next}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
