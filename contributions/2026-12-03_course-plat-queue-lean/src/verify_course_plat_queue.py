"""Exact-Q verifier for arXiv:2612.00231 (Self-hosted university course platform burst queuing stability)."""
import hashlib

def main():
    s1, s2, cap_per_worker = 4, 10, 250  # req/s
    burst_lam = 1800
    assert burst_lam > s1 * cap_per_worker
    assert burst_lam < s2 * cap_per_worker
    headroom_gain = (s2 - s1) * cap_per_worker
    assert headroom_gain == 1500
    line = f"burst={burst_lam} cap4={s1*cap_per_worker} cap10={s2*cap_per_worker} gain={headroom_gain}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
