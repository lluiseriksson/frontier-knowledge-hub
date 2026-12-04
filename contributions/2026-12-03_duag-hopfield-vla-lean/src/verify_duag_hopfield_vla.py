"""Exact-Q verifier for arXiv:2612.03855 (DuAG dual-path Hopfield guidance linear superposition)."""
import hashlib

def main():
    v_base, w1, g1, w2, g2 = 40, 3, 5, 2, -4
    v_guided = v_base + w1 * g1 + w2 * g2
    assert v_guided == 47 and v_base + 0 * g1 + 0 * g2 == v_base
    line = f"base={v_base} guided={v_guided} shift={v_guided - v_base}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
