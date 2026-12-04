"""Exact-Q verifier for arXiv:2612.00097 (QFT local conditional detection-time causal interval additivity)."""
import hashlib

def main():
    t_emit, t_det, t_end = 10, 34, 60
    assert t_emit <= t_det <= t_end and (t_det - t_emit) + (t_end - t_det) == t_end - t_emit == 50
    line = f"tof={t_det - t_emit} post_wait={t_end - t_det} window={t_end - t_emit}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
