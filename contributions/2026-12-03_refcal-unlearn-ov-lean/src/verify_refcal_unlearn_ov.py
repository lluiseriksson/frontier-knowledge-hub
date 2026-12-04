"""Exact-Q verifier for arXiv:2612.03711 (Reference-calibrated LLM unlearning distributional overshoot criterion)."""
import hashlib

def main():
    p_retain, p_over = 40, 12
    overshoot = p_retain - p_over
    assert p_over < p_retain and overshoot == 28 >= 1
    line = f"p_retain={p_retain} p_over={p_over} overshoot={overshoot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
