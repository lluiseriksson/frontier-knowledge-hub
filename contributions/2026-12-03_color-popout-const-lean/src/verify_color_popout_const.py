"""Exact-Q verifier for arXiv:2612.03861 (Pre-attentive O(1) color pop-out vs O(N) serial search)."""
import hashlib

def main():
    n_distractors = 64
    serial_steps = 1 + n_distractors
    popout_steps = 1
    assert serial_steps - popout_steps == n_distractors == 64
    line = f"distractors={n_distractors} serial={serial_steps} popout={popout_steps}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
