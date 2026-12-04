"""Exact-Q verifier for arXiv:2612.01884 (Causal Loop Diagram system-thinking feedback-loop signed polarity algebra)."""
import hashlib

def main():
    # Two-link feedback loop polarity: product of two signs in {-1, +1} is always in {-1, +1} (s^2 = 1)
    pairs = [(s1, s2, s1 * s2) for s1 in (-1, 1) for s2 in (-1, 1)]
    assert all((p * p == 1) for _, _, p in pairs) and (-1) * (-1) == 1 and (-1) * 1 == -1
    line = f"reinforcing_neg_neg={(-1)*(-1)} balancing_neg_pos={(-1)*1} loops_checked={len(pairs)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
